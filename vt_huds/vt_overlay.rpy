## VT overlay - floats cherry widgets over base game screens without overriding them
init python:
    config.overlay_screens.append("vt_cherry_overlay")

# Native girl widgets (CA 0.6505+).
init python:
    def vt_native_cherry_widget_available():
        return bool(
            globals().get("database_girl_widgets") and "vt_cherry_info" in database_girl_widgets
        )

    def _vt_native_cherry_status(girl):
        """Return the icon path, countdown, peak-day flag, and tooltip."""
        # Reveal pregnancy only when the player knows about it.
        images = "_mods/content/elkrose_vt/extra_images/"
        if getattr(girl, "player_knows_pregnant", False) and getattr(girl, "pregnant", False):
            due = vt_ct_due_in(girl)
            days = None if due is None else max(0, int(due))
            if days is None:
                description = "Pregnant.\nDue date unknown."
            elif days == 0:
                description = "Pregnant.\nBirth due any day now."
            else:
                description = "Pregnant.\n{} day{} until birth.".format(days, "" if days == 1 else "s")
            return images + "feeding_bottle.png", days, False, description

        if (
            not getattr(girl, "bc_status_known", False)
            or getattr(girl, "birth_control", None) is None
        ):
            return images + "HUDVT_idle.png", None, False, "Fertility and birth control status unknown."

        protected = bool(girl.birth_control)
        icon = images + ("bc_token.png" if protected else "nobc_token.png")
        description = "Birth control active." if protected else "No birth control."
        cycle_method = getattr(girl, "days_from_ideal_fertility", None)
        day_diff = (
            cycle_method(with_direction=True)
            if callable(cycle_method) and getattr(girl, "ideal_fertile_day", None) is not None
            else None
        )
        if day_diff is None:
            return icon, None, False, description + " Cycle timing unavailable."

        # The signed -3 through +1 window stays independent of hidden pregnancy.
        fertile_window = -3 <= day_diff <= 1
        days = 0 if fertile_window else int((-3 - day_diff) % 30)
        ovulation_days = int((-day_diff) % 30)
        if day_diff == 0:
            ovulation_text = "Ovulation day."
        elif day_diff == 1:
            ovulation_text = "1 day past ovulation."
        else:
            ovulation_text = "{} day{} until ovulation.".format(
                ovulation_days, "" if ovulation_days == 1 else "s"
            )

        if not protected and fertile_window:
            peak = day_diff == 0
            if not peak:
                description += "\nHighly fertile."
            description += "\n" + ovulation_text
            # Display cycle fertility before birth-control protection.
            fertility_method = getattr(girl, "effective_fertility", None)
            fertility = (
                fertility_method()
                if callable(fertility_method) and getattr(girl, "fertility_percent", None) is not None
                else None
            )
            description += (
                "\n{:.1f}% fertility.".format(fertility)
                if fertility is not None
                else "\nFertility unavailable."
            )
            return images + "nobc_fertile_cum.png", int(-day_diff), peak, description

        if days == 0:
            description += "\nProjected fertile window today."
        elif protected:
            description += "\n{} day{} until projected fertile window.".format(
                days, "" if days == 1 else "s"
            )
        else:
            description += "\n{} day{} until highly fertile.".format(
                days, "" if days == 1 else "s"
            )
        return icon, days, False, description + "\n" + ovulation_text

    def _vt_native_cherry_icon(girl, from_home_visit_menu):
        icon, days, peak, _description = _vt_native_cherry_status(girl)
        if days is None and not peak:
            return icon

        def build():
            image = Image(icon)
            if peak:
                aura = Transform(
                    image, xysize=(50, 50), blur=3,
                    matrixcolor=ColorizeMatrix("#FFD15C", "#FFD15C"),
                )
                flower = Transform(image, xysize=(42, 42))
                image = LiveComposite((50, 50), (0, 0), aura, (4, 4), flower)

            number_size = 24
            if days >= 100:
                number_size = 19
            elif days >= 10 or days < 0:
                number_size = 22

            # Montserrat lacks the star glyph; use the bundled DejaVu font for it.
            marker = Text(
                "\u2605" if peak else str(days),
                font="DejaVuSans-Bold.ttf" if peak else header_font,
                size=28 if peak else number_size,
                color="#FFE38C" if peak else "#FFFFFF",
                outlines=[(2, "#161212", 0, 0)],
                xalign=0.5,
                yalign=0.5,
            )
            return Fixed(image, marker, xysize=(50, 50))

        # Reuse the native image cache when available.
        cached_image = globals().get("get_cached_image")
        if cached_image:
            return cached_image(("vt_cherry_status_icon", icon, days, peak), build)
        return build()

    def _vt_native_cherry_tooltip(girl, from_home_visit_menu):
        return "{color=#ff0000}Cherry Info.{/color}\n" + _vt_native_cherry_status(girl)[3]

    def _vt_native_cherry_action(girl, from_home_visit_menu):
        return Function(renpy.show_screen, "vtmod_virgin_preg_ui", girl=girl)

    # Group named daily actions, keeping finishes separate and anonymous encounters hidden.
    VT_DAILY_CONTACT_GROUPS = (
        ("Vaginal intercourse", ("fuck_pussy", "sleep_fuck_pussy")),
        ("Anal intercourse", ("fuck_ass", "sleep_fuck_ass")),
        ("Oral", (
            "blowjob", "sleep_blowjob", "use_mouth", "lick_pussy",
            "lick_ass", "rimjob", "forced_lick_pussy",
        )),
        ("Manual", (
            "handjob", "finger_pussy", "finger_ass", "tease_clit", "tease_ass",
            "grope_pussy", "grope_ass", "grope_boobs", "grope_thighs", "pinch_nipple",
        )),
        ("Breast/thigh contact", (
            "fuck_boobs", "sleep_fuck_boobs", "fuck_thighs", "sleep_fuck_thighs",
        )),
        ("Toy use", ("insert_buttplug", "insert_pussy_acc", "attach_nipple_acc")),
    )
    VT_DAILY_FINISH_GROUPS = (
        ("Vaginal", ("creampie_pussy", "sleep_creampie_pussy")),
        ("Anal", ("creampie_ass", "sleep_creampie_ass")),
        ("Oral", ("creampie_mouth", "sleep_creampie_mouth")),
        ("External", (
            "facial", "sleep_facial", "cumshot_pussy", "sleep_cumshot_pussy",
            "cumshot_ass", "sleep_cumshot_ass", "cumshot_boobs", "sleep_cumshot_boobs",
            "cumshot_thighs", "sleep_cumshot_thighs", "cum_in_panties",
        )),
    )

    def _vt_daily_action_counts(girl, groups):
        history = getattr(girl, "daily_action_tracker", None) or {}
        counts = []
        for name, actions in groups:
            count = sum(history.get(action, 0) or 0 for action in actions)
            if count > 0:
                counts.append((name, count))
        return counts

    def _vt_has_daily_activity(girl):
        # The VT day flag also covers legacy and custom action paths.
        return bool(
            getattr(girl, "had_sex_today", False)
            or _vt_daily_action_counts(girl, VT_DAILY_CONTACT_GROUPS + VT_DAILY_FINISH_GROUPS)
        )

    def _vt_daily_activity_tooltip(girl, from_home_visit_menu):
        contacts = _vt_daily_action_counts(girl, VT_DAILY_CONTACT_GROUPS)
        finishes = _vt_daily_action_counts(girl, VT_DAILY_FINISH_GROUPS)
        lines = ["{color=#ff0000}Today's Activity{/color}"]
        lines.extend("{}: {}".format(name, count) for name, count in contacts)
        if finishes:
            lines.append(
                "Finish actions: " + ", ".join("{} {}".format(name, count) for name, count in finishes)
            )
        if not contacts and not finishes:
            lines.append("Activity recorded today.")

        deposits = getattr(girl, "parts_covered_in_cum", None) or {}
        lines.append("Internal semen (ml):")
        lines.append("Vaginal {:.1f} | Anal {:.1f} | Mouth {:.1f}".format(
            deposits.get("in_pussy", 0) or 0,
            deposits.get("in_ass", 0) or 0,
            deposits.get("mouth", 0) or 0
        ))
        # The daily update caps retained exposure at four and consumes one unit per day.
        risk_days = min(4, max(0, int(getattr(girl, "vaginal_cum", 0) or 0)))
        lines.append("Pregnancy risk window: {} day{}".format(risk_days, "" if risk_days == 1 else "s"))
        return "\n".join(lines)

    def _vt_get_girl_widgets(girl, shown_widgets, from_home_visit_menu=False):
        if vt_native_cherry_widget_available() and "all" not in shown_widgets:
            # Phone and Quick Overview request explicit widget lists.
            overview = renpy.get_screen("girl_quick_overview")
            if "vt_cherry_info" in shown_widgets or from_home_visit_menu or (
                overview is not None and overview.scope.get("girl") is girl
                and "homework_assignment" in shown_widgets
            ):
                shown_widgets = list(shown_widgets)
                for widget_id in ("vt_cherry_info", "vt_daily_activity"):
                    if widget_id not in shown_widgets:
                        shown_widgets.append(widget_id)

        return store._vt_previous_get_girl_widgets(girl, shown_widgets, from_home_visit_menu)

    def vt_register_native_cherry_widget():
        if globals().get("database_girl_widgets"):
            database_girl_widgets["vt_cherry_info"] = {
                "name": "Cherry Info",
                "icon": _vt_native_cherry_icon,
                "tooltip": _vt_native_cherry_tooltip,
                "action": _vt_native_cherry_action,
            }
            database_girl_widgets["vt_daily_activity"] = {
                "name": "Today's Activity",
                "icon": "_mods/content/elkrose_vt/extra_images/hadsextoday.png",
                "tooltip": _vt_daily_activity_tooltip,
                "filter_requirements": "not _vt_has_daily_activity(girl)",
            }
            if not getattr(store, "_vt_girl_widget_resolver_installed", False):
                store._vt_previous_get_girl_widgets = store.get_girl_widgets
                store.get_girl_widgets = _vt_get_girl_widgets
                store._vt_girl_widget_resolver_installed = True

init 10 python:
    vt_register_native_cherry_widget()


# Labels whose conversation menu is addressed to the mother (talker = mother) even
# though selected_girl stays the daughter. Used by the convo_menu cherry below.
define vt_mother_convo_labels = {"home_visit_mother_discussion"}

# Last label reached at runtime, so the overlay can tell which conversation it is
# floating over. Set by the chained config.label_callback installed below.
default vt_active_label = ""

# Sex-act history per girl (id -> {"act", "raw"}) for the penetration->oral reaction. Two slots because the
# recorder runs before the oral hook: vt_last_act_by_girl = most recent act; vt_prev_act_by_girl = the one
# before it (what vt_catch_oral_sex reads). Reset each encounter below.
default vt_prev_act_by_girl = {}
default vt_last_act_by_girl = {}

# Girl ids who conceded "finish inside" this encounter only (03_vt_pullout_coercion.rpy). Permanent
# version = the girl's vt_accepts_vaginal_creampie flag.
default vt_creampie_session = set()

# Shared by the base label callback and standalone VT booth encounters.
init python:
    def vt_reset_sex_session():
        """Clear encounter-only VT state; permanent preferences and decisions stay intact."""
        try:
            vt_reset_gobare_session()
        except Exception:
            pass
        store.vt_finish_session = {}
        store.vt_finish_closing_contexts = {}
        store.vt_booth_buildup_context = None
        # Fresh encounter -> no "previous act" yet (used by the penetration->oral reaction).
        try:
            store.vt_prev_act_by_girl.clear()
            store.vt_last_act_by_girl.clear()
        except Exception:
            store.vt_prev_act_by_girl = {}
            store.vt_last_act_by_girl = {}
        # Fresh encounter -> this-session "finish inside" concessions revert.
        try:
            store.vt_creampie_session.clear()
        except Exception:
            store.vt_creampie_session = set()
        # Fresh encounter -> pullout-failure wear counter resets (03_vt_pullout_coercion.rpy).
        store.vt_pullout_fail_count = 0
        store.vt_pullout_result = None
        store.vt_force_creampie_active = False
        store.vt_force_finisher_compensation = False
        store.vt_pullout_external_active = False
        store.vt_forced_girl = None
        store.vt_force_outcome_this_session = None
        store.vt_forced_girl_was_virgin = False
        store.vt_orig_se_end_label = None
        store.vt_orig_se_use_generic_ending = None

# Chained label_callback (runs late to wrap base/other-mod callbacks). Underscore name = not saved.
init 100 python:
    def _vt_label_callback(name, abnormal):
        store.vt_active_label = name
        if name == "start_sex_interaction":
            vt_reset_sex_session()
        _prev = getattr(store, "_vt_prev_label_callback", None)
        if _prev is not None:
            renpy.easy.run_callbacks(_prev, name, abnormal)

    if not getattr(store, "_vt_label_callback_installed", False):
        store._vt_prev_label_callback = config.label_callback
        config.label_callback = _vt_label_callback
        store._vt_label_callback_installed = True

transform vt_appear_after_popup:
    alpha 0.0
    pause 0.5
    alpha 1.0

init python:
    from functools import partial as _vt_partial
    from time import monotonic as _vt_monotonic

    _VT_HOVER_CHERRY_KEY = "elkrose_vt.hover_cherry"
    _VT_HOVER_CHERRY_GRACE = 0.9

    def _vt_rendered_panel_bounds(displayable, fitter, x=0, y=0):
        if getattr(displayable, "atl", None) is fitter:
            width, height = displayable.render_size
            return x, y, width, height

        for child, (dx, dy) in zip(getattr(displayable, "children", ()), getattr(displayable, "offsets", ())):
            bounds = _vt_rendered_panel_bounds(child, fitter, x + dx, y + dy)
            if bounds is not None:
                return bounds

        return None

    def _vt_place_panel_cherry(screen_name, transform_name, trans, st, at):
        screen = renpy.get_screen(screen_name)
        if screen is None:
            trans.alpha = 0.0
            return

        # Use the base panel's rendered offsets, including its parent padding.
        screen_width, screen_height = config.screen_width, config.screen_height
        renpy.render(screen, screen_width, screen_height, st, at)
        panel_transform = getattr(store, transform_name)
        bounds = _vt_rendered_panel_bounds(screen.child, panel_transform.atl)
        if bounds is None:
            trans.alpha = 0.0
            return

        panel_x, panel_y, _, panel_height = bounds
        row_width, row_height = renpy.render(trans.child, screen_width, screen_height, st, at).get_size()
        margin = getattr(store, "tooltip_edge_margin", 0)
        gap = 4
        x = max(margin, min(panel_x, screen_width - margin - row_width))
        y = panel_y + panel_height + gap
        if y + row_height > screen_height - margin:
            y = max(margin, panel_y - gap - row_height)

        trans.pos = (int(x), int(y))
        trans.anchor = (0, 0)
        trans.alpha = 1.0


    def _vt_hover_cherry_target(tooltip, blocked):
        if renpy.predicting():
            return None, False

        # Session state only. A new interaction location or a detail popup releases the hover.
        context = renpy.game.context()
        owner = (id(context), context.current)
        hover = renpy.session.get(_VT_HOVER_CHERRY_KEY)
        if blocked or (hover is not None and hover["owner"] != owner):
            renpy.session.pop(_VT_HOVER_CHERRY_KEY, None)
            hover = None
        if blocked:
            return None, False

        now = _vt_monotonic()
        if isinstance(tooltip, Girl):
            if hover is None or hover["girl"] is not tooltip:
                hover = {"owner": owner, "girl": tooltip, "since": now,
                         "position": None, "inside": False, "deadline": None}
                renpy.session[_VT_HOVER_CHERRY_KEY] = hover
            hover["deadline"] = None
            return tooltip, False

        if hover is None:
            return None, False
        if hover["inside"]:
            return hover["girl"], False
        if hover["position"] is None or now - hover["since"] < persistent.tooltip_fade_in_delay:
            renpy.session.pop(_VT_HOVER_CHERRY_KEY, None)
            return None, False

        if hover["deadline"] is None:
            hover["deadline"] = now + _VT_HOVER_CHERRY_GRACE
        return hover["girl"], True

    def _vt_hover_cherry_pointer(girl, inside):
        hover = renpy.session.get(_VT_HOVER_CHERRY_KEY)
        if hover is not None and hover["girl"] is girl:
            hover["inside"] = inside
            hover["deadline"] = None
            renpy.restart_interaction()

    def _vt_expire_hover_cherry():
        hover = renpy.session.get(_VT_HOVER_CHERRY_KEY)
        if hover is not None and hover["deadline"] is not None and _vt_monotonic() >= hover["deadline"]:
            renpy.session.pop(_VT_HOVER_CHERRY_KEY, None)
            renpy.restart_interaction()

    def _vt_place_hover_cherry(girl, trans, st, at):
        hover = renpy.session.get(_VT_HOVER_CHERRY_KEY)
        if hover is None or hover["girl"] is not girl:
            trans.alpha = 0.0
            return

        # Keep the last visible anchor when a tracker icon takes focus from the girl.
        if GetTooltip() is girl:
            # The older tooltip uses the fade transform on its positioned frame.
            transform_name = "tooltip_fit_in_window"
            if getattr(getattr(store, transform_name, None), "atl", None) is None:
                transform_name = "tooltip_fade_in"
            _vt_place_panel_cherry("tooltip_overlay", transform_name, trans, st, at)
            if trans.alpha:
                hover["position"] = trans.pos

        trans.alpha = 0.0 if hover["position"] is None else 1.0
        if hover["position"] is not None:
            trans.pos = hover["position"]
            trans.anchor = (0, 0)


    def _vt_rendered_windows(displayable, x=0, y=0):
        if isinstance(displayable, renpy.display.viewport.Viewport):
            return
        if isinstance(displayable, renpy.display.layout.Window) and displayable.window_size[1]:
            yield displayable, x, y

        for child, (dx, dy) in zip(getattr(displayable, "children", ()), getattr(displayable, "offsets", ())):
            yield from _vt_rendered_windows(child, x + dx, y + dy)

    def _vt_booth_action_menu():
        choice = renpy.get_screen("choice")
        # Both booth menus always include their own finish-visit action.
        return choice is not None and any(
            getattr(item.action, "value", None) in ("vt_bar_booth_finish", "vt_booth_finish")
            for item in choice.scope.get("items", ())
        )

    def _vt_place_booth_condom(trans, st, at):
        x, y = 10, 10
        screen = renpy.get_screen("girl_hud")
        if screen is not None:
            # The portrait screen has already been drawn beneath this overlay.
            panel = next(_vt_rendered_windows(screen.child), None)
            if panel is not None:
                frame, x, y = panel
                x += frame.window_size[0] + 8
                y += max(0, (frame.window_size[1] - 50) // 2)

        trans.pos = (int(x), int(y))
        trans.anchor = (0, 0)


    def _vt_place_exam_outro_cherry(card_index, count, trans, st, at):
        screen = renpy.get_screen("exam_outro_screen", layer="master")
        trans.alpha = 0.0
        trans.events = False
        if screen is None:
            return

        width, height = config.screen_width, config.screen_height
        renpy.render(screen, width, height, st, at)
        # Only the student report cards are tall, narrow frames outside the homework viewports.
        cards = [(x, y) for card, x, y in _vt_rendered_windows(screen.child)
                 if card.window_size[0] < width / 2 and card.window_size[1] >= height * 0.8]
        if len(cards) != count:
            return

        x, y = cards[card_index]
        trans.pos = (int(x + 56), int(y + 25))
        trans.anchor = (0, 0)
        trans.alpha = 1.0
        trans.events = True

    def _vt_is_portrait_stack(column, size):
        if getattr(column, "default_layout", None) != "vertical" or not column.children or not column.offsets:
            return False
        portrait = column.children[0]
        return (getattr(portrait, "default_layout", None) == "fixed" and size
                and portrait.style.xmaximum == portrait.style.ymaximum == size)

    def _vt_review_cherry_area(displayable, st, at):
        for panel, panel_x, panel_y in _vt_rendered_windows(displayable):
            row = panel.child
            if getattr(row, "default_layout", None) != "horizontal" or len(row.offsets) < 2:
                continue
            column = row.children[0]
            if getattr(column, "default_layout", None) != "vertical":
                continue

            # The first column holds the portrait and identity; the report begins at the next column.
            for portrait_row, (portrait_x, portrait_y) in zip(column.children, column.offsets):
                if getattr(portrait_row, "default_layout", None) != "horizontal" or not portrait_row.offsets:
                    continue
                stack = portrait_row.children[-1]
                if not _vt_is_portrait_stack(stack, portrait_row.style.ymaximum):
                    continue

                row_x, row_y = panel.offsets[0]
                column_x, column_y = row.offsets[0]
                stack_x, stack_y = portrait_row.offsets[-1]
                left = column_x + portrait_x + stack_x
                available_width = row.offsets[1][0] - left - (row.style.spacing or 0)
                if available_width <= 0:
                    continue
                last_line = renpy.render(stack.children[-1], int(available_width), config.screen_height, st, at)
                identity_bottom = (panel_y + row_y + column_y + portrait_y + stack_y
                                   + stack.offsets[-1][1] + last_line.get_size()[1])
                return panel_x + row_x + left, available_width, identity_bottom, panel_y + panel.window_size[1]

        return None

    def _vt_place_review_cherry(trans, st, at):
        screen = renpy.get_screen("girl_review_menu", layer="master")
        trans.alpha = 0.0
        trans.events = False
        if screen is None:
            return

        width, height = config.screen_width, config.screen_height
        renpy.render(screen, width, height, st, at)
        area = _vt_review_cherry_area(screen.child, st, at)
        if area is None:
            return

        x, available_width, identity_bottom, panel_bottom = area
        row_width, row_height = renpy.render(trans.child, width, height, st, at).get_size()
        gap = 4
        zoom = min(1.0, available_width / row_width, (panel_bottom - identity_bottom - 2 * gap) / row_height)
        if zoom <= 0:
            return

        trans.zoom = zoom
        trans.pos = (int(x + (available_width - row_width * zoom) / 2), int(identity_bottom + gap))
        trans.anchor = (0, 0)
        trans.alpha = 1.0
        trans.events = True

    def _vt_phone_portrait_rails(displayable, x=0, y=0, card_bottom=None):
        if isinstance(displayable, renpy.display.viewport.Viewport):
            return
        if isinstance(displayable, renpy.display.layout.Window) and displayable.window_size[1]:
            card_bottom = y + displayable.window_size[1]

        placed = list(zip(getattr(displayable, "children", ()), getattr(displayable, "offsets", ())))
        # The native portrait row contains the optional icon stack and a column
        # whose first child is the square portrait. Ignore the contact grid.
        if getattr(displayable, "default_layout", None) == "horizontal" and 1 <= len(placed) <= 2:
            column, (column_x, column_y) = placed[-1]
            size = displayable.style.ymaximum
            if _vt_is_portrait_stack(column, size):
                portrait_x = column_x + column.offsets[0][0]
                portrait_y = column_y + column.offsets[0][1]
                if len(placed) == 2:
                    icons, (rail_x, rail_y) = placed[0]
                else:
                    # With no stock buttons the centered portrait leaves a narrow gutter.
                    icons, rail_x, rail_y = None, 0, portrait_y
                rail_top = y + rail_y
                portrait_height = portrait_y + size - rail_y
                available_height = portrait_height
                if icons is not None and card_bottom is not None:
                    # The rail stays clear beside the name and stats below the portrait.
                    available_height = card_bottom - rail_top - 8
                yield x + rail_x, rail_top, portrait_x - rail_x, portrait_height, available_height, icons
                return

        for child, (dx, dy) in placed:
            yield from _vt_phone_portrait_rails(child, x + dx, y + dy, card_bottom)

    def _vt_place_phone_cherry(panel_index, trans, st, at):
        screen = renpy.get_screen("home_visit_call_menu", layer="master")
        trans.alpha = 0.0
        trans.events = False
        if screen is None:
            return

        screen_width, screen_height = config.screen_width, config.screen_height
        renpy.render(screen, screen_width, screen_height, st, at)
        rails = sorted(_vt_phone_portrait_rails(screen.child), key=lambda rail: rail[1])
        if len(rails) != 2:
            return

        x, y, width, portrait_height, available_height, icons = rails[panel_index]
        if icons is not None:
            width, buttons_height = renpy.render(icons, int(width), int(portrait_height), st, at).get_size()
            offset = buttons_height + (icons.style.spacing or 0)
        else:
            offset = 0

        column_width, column_height = renpy.render(trans.child, screen_width, screen_height, st, at).get_size()
        available_width = width if icons is not None else width - 2
        zoom = min(1.0, available_width / column_width, (available_height - offset) / column_height)
        if zoom <= 0:
            return

        trans.zoom = zoom
        trans.pos = (int(x + (width - column_width * zoom) / 2), int(y + offset))
        trans.anchor = (0, 0)
        trans.alpha = 1.0
        trans.events = True


screen vt_cherry_overlay():
    zorder 50
    modal False

    $ _vt_girl    = getattr(store, "selected_girl", None)
    $ _vt_part    = getattr(store, "participant", None)
    $ _vt_tooltip = GetTooltip()

    # Girl quick overview popup - takes priority so it replaces any exam/sex cherry
    if renpy.get_screen("girl_quick_overview"):
        $ _vt_qo = renpy.get_screen("girl_quick_overview")
        $ _vt_qo_girl = _vt_qo.scope.get("girl") if _vt_qo else None
        if _vt_qo_girl and not vt_native_cherry_widget_available():
            if renpy.has_screen("girl_sub_screen_info_and_stats"):
                fixed at vt_appear_after_popup, Transform(function=_vt_partial(_vt_place_panel_cherry, "girl_quick_overview", "center_appear")):
                    fit_first True
                    use cherry_window_row(girl=_vt_qo_girl, position="tooltip", border_color="#664444", border_size=2, icon_size=36) id "vt_qo_cherry"
            else:
                # The older popup has a distinct Events layout.
                $ _vt_qo_yoffset = 450 if _vt_qo_girl.events else 480
                fixed at vt_appear_after_popup:
                    use cherry_window_row(girl=_vt_qo_girl, position="tooltip", xoffset=343, yoffset=_vt_qo_yoffset, border_color="#664444", border_size=2, icon_size=36) id "vt_qo_cherry"

    # Exam classroom
    elif renpy.get_screen("exam_menu", layer="master"):
        use condom_cherry(position="top_left") id "vt_ec_condom"

    elif renpy.get_screen("exam_actions_menu", layer="master"):
        if _vt_girl:
            use condom_cherry(position="top_left") id "vt_ea_condom"
            use cherry_window_row(girl=_vt_girl, position="top", yoffset=100, border_color="#664444", border_size=2, icon_size=36) id "vt_ea_cherry"

    elif renpy.get_screen("exam_outro_screen", layer="master"):
        # Native class-end pickers own the screen until dismissed.
        if not any(renpy.get_screen(name) for name in (
            "set_stolen_clothing_types", "steal_clothing_selection_screen",
            "girl_homework_assignment_menu", "after_class_punishment_selection_screen"
        )):
            $ _vt_eo_girls = exam_manager.girls_in_exam.get("player", []) + exam_manager.girls_who_left_early
            for _vt_eo_i, _vt_eo_girl in enumerate(_vt_eo_girls):
                fixed at Transform(function=_vt_partial(_vt_place_exam_outro_cherry, _vt_eo_i, len(_vt_eo_girls))):
                    fit_first True
                    use cherry_window_column(girl=_vt_eo_girl, position="exam_outro", border_color="#664444", border_size=2, icon_size=25) id "vt_eo_cherry_{}".format(_vt_eo_i)

    elif renpy.get_screen("sex_interaction_menu", layer="master"):
        if _vt_girl:
            use condom_cherry(position="top_right") id "vt_si_condom"
            use cherry_window_row(girl=_vt_girl, position="top_left", border_color="#664444", border_size=2, icon_size=36) id "vt_si_cherry"

    elif renpy.get_screen("sex_outro_screen", layer="master"):
        $ _vt_so_girls = [p for p in getattr(store, "se_participants", []) if isinstance(p, Girl)]
        if _vt_so_girls:
            $ _vt_so_n = len(_vt_so_girls)
            use condom_cherry(position="top") id "vt_so_condom"
            for _vt_so_i, _vt_so_girl in enumerate(_vt_so_girls):
                use cherry_window_row(girl=_vt_so_girl, position="sex_outro", xoffset=-(_vt_so_n-1)*950//2+_vt_so_i*950, yoffset=150, border_color="#664444", border_size=2, icon_size=36) id "vt_so_cherry_{}".format(_vt_so_i)

    elif getattr(store, "vt_booth_overlay_girl", None) is not None:
        use vt_booth_arousal_overlay(girl=store.vt_booth_overlay_girl) id "vt_booth_arousal"

    elif renpy.get_screen("girl_review_menu", layer="master"):
        if _vt_girl and not vt_native_cherry_widget_available():
            if renpy.has_screen("girl_sub_screen_info_and_stats"):
                fixed at Transform(function=_vt_place_review_cherry):
                    fit_first True
                    use cherry_window_row(girl=_vt_girl, position="tooltip", border_color="#664444", border_size=1, icon_size=20, vertical_padding=1) id "vt_gr_cherry"
            else:
                use cherry_window_row(girl=_vt_girl, position="girl_review", border_color="#664444", border_size=2, icon_size=32) id "vt_gr_cherry"

    elif renpy.get_screen("home_visit_call_menu", layer="master"):
        if not vt_native_cherry_widget_available() and renpy.has_screen("home_visit_search_input"):
            if isinstance(_vt_girl, Girl) and getattr(_vt_girl, "mother", None) is not None:
                $ _vt_hv_pair = (_vt_girl.mother, _vt_girl) if home_visit_show_mothers else (_vt_girl, _vt_girl.mother)
                for _vt_hv_panel, _vt_hv_person in enumerate(_vt_hv_pair):
                    $ _vt_hv_frame_width = None if _vt_hv_person.expelled or _vt_hv_person.left_academy else 50
                    fixed at Transform(function=_vt_partial(_vt_place_phone_cherry, _vt_hv_panel)):
                        fit_first True
                        use cherry_window_column(girl=_vt_hv_person, position="call_menu", border_color="#664444", border_size=1, icon_size=26, icon_spacing=4, frame_width=_vt_hv_frame_width) id "vt_hv_selected_{}".format(_vt_hv_panel)
        elif not vt_native_cherry_widget_available():
            $ _vt_hv_girls = getattr(store, "callable_girls", [])
            $ _vt_hv_per   = getattr(store, "home_visit_per_page", 9)
            $ _vt_hv_page  = getattr(store, "home_visit_page", 0)
            $ _vt_hv_slice = _vt_hv_girls[_vt_hv_page * _vt_hv_per : _vt_hv_page * _vt_hv_per + _vt_hv_per]
            for _vt_hv_i, _vt_hv_girl in enumerate(_vt_hv_slice):
                $ _vt_hv_cx = 22 + (_vt_hv_i % 3) * 630   # card left edge
                $ _vt_hv_cy = 95 + (_vt_hv_i // 3) * 325  # card top edge
                use cherry_window_row(girl=_vt_hv_girl.mother, position="tooltip", xoffset=_vt_hv_cx + 77, yoffset=_vt_hv_cy + 112, border_color="#664444", border_size=1, icon_size=18) id "vt_hv_m_{}".format(_vt_hv_i)
                # Daughter's widget runs as a column down the far-right edge of the card so
                # it clears the base-game status text (grades / grace / "Currently at ...").
                use cherry_window_column(girl=_vt_hv_girl, position="call_menu", xoffset=_vt_hv_cx + 575, yoffset=_vt_hv_cy + 112, border_color="#664444", border_size=1, icon_size=16) id "vt_hv_d_{}".format(_vt_hv_i)

    elif renpy.get_screen("choice") and isinstance(_vt_girl, Girl) and renpy.get_screen("girl_hud"):
        # On the home-visit mother discussion the player is talking to the mother,
        # but selected_girl stays the daughter — show the mother's cherry data there.
        $ _vt_convo_girl = _vt_girl
        if vt_active_label in vt_mother_convo_labels and _vt_girl.mother:
            $ _vt_convo_girl = _vt_girl.mother
        use cherry_window_row(girl=_vt_convo_girl, position="convo_menu", xoffset=17, yoffset=-85, border_color="#664444", border_size=2, icon_size=36) id "vt_choice_cherry"

    if renpy.get_screen("single_girl_rating_menu", layer="master"):
        use vtmod_preg_check_pane() id "vt_preg_pane"

    if _vt_booth_action_menu():
        if not (renpy.get_screen("girl_quick_overview") or renpy.get_screen("vt_select_condom")):
            fixed at Transform(function=_vt_place_booth_condom):
                fit_first True
                use hud_condom_cherry(icon_size=50) id "vt_booth_condom"
    elif renpy.get_screen("player_hud"):
        use hud_condom_cherry(position="top_right", icon_size=32) id "vt_ph_condom"

    $ _vt_hover_blocked = renpy.get_screen("girl_quick_overview") or renpy.get_screen("vtmod_ui") or renpy.get_screen("vt_select_condom") or not renpy.get_screen("tooltip_overlay")
    $ _vt_hover_girl, _vt_hover_expires = _vt_hover_cherry_target(_vt_tooltip, _vt_hover_blocked)
    if _vt_hover_girl is not None:
        fixed at tooltip_fade_in, Transform(function=_vt_partial(_vt_place_hover_cherry, _vt_hover_girl)):
            fit_first True
            use cherry_window_row(girl=_vt_hover_girl, position="tooltip", border_color="#664444", border_size=2, icon_size=36) id "vt_tt_cherry"
            mousearea:
                area (0, 0, 1.0, 1.0)
                hovered Function(_vt_hover_cherry_pointer, _vt_hover_girl, True, _update_screens=False)
                unhovered Function(_vt_hover_cherry_pointer, _vt_hover_girl, False, _update_screens=False)
                id "vt_tt_area_{}".format(_vt_hover_girl.id)
        if _vt_hover_expires:
            timer 0.1 repeat True action Function(_vt_expire_hover_cherry, _update_screens=False)
