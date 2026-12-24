# Daily schedule and clock cursor; the voicemail inbox survives day changes.
default vt_peak_call_day = -1
default vt_peak_call_queue = []
default vt_peak_call_last_minute = -1
default vt_peak_call_open = None
default vt_peak_call_voicemails = []

init -3 python:
    VT_PEAK_CALL_ASK = "Would you call me on your most fertile day?"
    VT_PEAK_CALL_MANAGE = "About those calls we talked about..."
    VT_PEAK_CALL_START = 8 * 60
    VT_PEAK_CALL_PLANNED_START = 12 * 60
    VT_PEAK_CALL_END = 18 * 60
    VT_PEAK_CALL_MAIL_DAYS = 7
    VT_PEAK_CALL_HOME_INVITE_BONUS = {"planned": 10, "spontaneous": 15}

    VT_PEAK_CALL_LINES = {
        "planned": {
            "neutral": [
                "You asked me to let you know when the timing was right. It's today. Can we talk in person?",
                "I kept track like we talked about. Today is my best day. Have you got time to see me?",
            ],
            "shy": [
                "Hi. I almost left a message instead. You asked me to tell you, and, well… today's the day.",
                "I wanted to tell you myself. It's the day we talked about. Could I see you later?",
            ],
            "direct": [
                "Remember what we talked about? Today is my most fertile day. Do you have time to see me?",
                "I'm glad you picked up. Today's the day I said I'd tell you about. When are you free?",
            ],
        },
        "spontaneous": {
            "neutral": [
                "I've been restless all morning. Then I realized who I wanted to see. Are you free later?",
                "Nothing's wrong. I just kept finding excuses to pick up my phone. Can I see you today?",
            ],
            "shy": [
                "I had a perfectly normal reason for calling until you picked up. Could we just spend a little time together?",
                "This is a bit out of the blue, I know. I wanted to hear your voice. Could I see you later?",
            ],
            "direct": [
                "I thought I could get through today without calling you. Evidently I was wrong. When are you free?",
                "I could make up a reason, but I'd rather just see you. Have you got time today?",
            ],
        },
    }

    VT_PEAK_CALL_AGREE_LINES = {
        "neutral": [
            "Yes, I can do that. I'd like us to talk when the timing's right.",
            "I wanted to bring it up myself. I'll give you a call when the day comes.",
        ],
        "shy": [
            "I think I'd like that. I'll call when it's time, even if I have to rehearse it first.",
            "Okay. I'd rather say it myself when the day comes. I'll let you know.",
        ],
        "direct": [
            "Yes. When the day comes, you'll hear it from me.",
            "I can keep track. I'll call when the timing's right.",
        ],
    }

    VT_PEAK_CALL_VOICEMAIL_LINES = {
        "planned": {
            "neutral": [
                "Hi. You asked me to let you know, and today's the day we talked about. Call me when you're free.",
                "It's me. I've been keeping track, and the timing looks right today. I hope we can talk later.",
            ],
            "shy": [
                "Hello... I almost hung up when your voicemail came on. I promised to tell you, so here goes: today's the day.",
                "I know you're busy. Just a little reminder about what we talked about. It's today. Hope to hear from you.",
            ],
            "direct": [
                "It's the day we were waiting for. Give me a call when you get a minute.",
                "Today's my most fertile day. I said I'd tell you, and here I am. Let me know if you're free.",
            ],
        },
        "spontaneous": {
            "neutral": [
                "Hey, I was thinking about you. Let me know if you've got some time to spend together today.",
                "I don't need anything. I just felt like seeing you. Call me when you can.",
            ],
            "shy": [
                "Hi... This is probably a little unexpected. I was wondering if you might want to see me later.",
                "Oh, it's voicemail. Well, I just wanted to hear from you. No hurry, okay?",
            ],
            "direct": [
                "I've got a feeling I'd enjoy some time with you today. Call me back if you're free.",
                "You're busy, I take it. Let me know when you've got a moment. I'd like to see you.",
            ],
        },
    }

    VT_PEAK_CALL_RETURN_LINES = {
        "planned": {
            "neutral": [
                "Thanks for calling back. I'm glad you got my message. Have you got time to talk today?",
                "I wasn't sure when you'd see my message. Do you think we could meet later?",
            ],
            "shy": [
                "Oh, hi! I'm glad you called back. I hope my message made sense.",
                "I was hoping you'd call. Do you have time to see me today?",
            ],
            "direct": [
                "There you are. You got my message, then. When can I see you?",
                "Thanks for getting back to me. Shall we make some time to talk today?",
            ],
        },
        "spontaneous": {
            "neutral": [
                "It's good to hear from you. I was wondering if we could get together today.",
                "Hey! Thanks for calling back. Are you doing anything later?",
            ],
            "shy": [
                "You called back! I didn't want to interrupt you earlier. Could we spend a little time together?",
                "I'm glad to hear your voice. I was hoping to see you today.",
            ],
            "direct": [
                "I was hoping you'd call. So, when are you free?",
                "Good timing. I've been looking forward to seeing you. What are you doing later?",
            ],
        },
    }

    VT_PEAK_CALL_DECLINE_LINES = {
        "neutral": [
            "I can talk about the idea. I'm not ready to make plans around it.",
            "I'd rather leave it open for now. I'll bring it up if I feel differently.",
        ],
        "shy": [
            "I'd feel a bit rushed if I promised that today. Can we leave it here for now?",
            "I haven't made up my mind. I'd like a little more time before we plan anything.",
        ],
        "direct": [
            "I'm not ready to try. Please leave the timing to me.",
            "I'm glad you asked. My answer for now is no.",
        ],
    }

    VT_PEAK_CALL_MEET_LINES = {
        "neutral": [
            "I'm {where} right now. Let me know if you're on your way.",
            "I'm {where} at the moment. I'd love to see you.",
        ],
        "shy": [
            "I'm {where}. It would be nice to see you, actually.",
            "Oh, you're coming? I'm {where} right now.",
        ],
        "direct": [
            "I'm {where}. Come find me when you're ready.",
            "Great! I'm {where} right now.",
        ],
    }

    VT_PEAK_CALL_HOME_YES = {
        "neutral": [
            "Your place sounds good. I'll meet you there.",
            "I'd like that. See you at your place in a little while.",
        ],
        "shy": [
            "All right. I'll come over, then. See you soon.",
            "I'd like to, yes. I'll get ready to head over.",
        ],
        "direct": [
            "Sounds like a plan. I'll meet you at yours.",
            "Your place it is. See you in a few.",
        ],
    }

    VT_PEAK_CALL_HOME_NO = {
        "neutral": [
            "I'd rather meet where I am for now, if that's okay.",
            "Maybe another time. Can we stick to meeting here today?",
        ],
        "shy": [
            "I'd be more comfortable meeting here, if you don't mind.",
            "I'm not quite up for that today. Could you come to me instead?",
        ],
        "direct": [
            "Let's keep it here today. I'd still like to see you.",
            "Not at your place today, but you're welcome to come see me.",
        ],
    }

    def vt_peak_call_agreement(girl):
        bucket = (getattr(girl, "mod_data", None) or {}).get("elkrose_vt", {})
        agreement = bucket.get("peak_day_call_agreed")
        return agreement if type(agreement) is bool else None

    def vt_peak_call_set_agreement(girl, agreed):
        bucket = vt_girl_bucket(girl)
        bucket["peak_day_call_agreed"] = agreed
        bucket["peak_day_call_since"] = time_manager.total_days

    def vt_peak_call_note_discussion(girl):
        if vt_peak_call_agreement(girl) is None:
            vt_peak_call_set_agreement(girl, False)

    def vt_peak_call_topic(girl):
        if vt_peak_call_agreement(girl) is True:
            return VT_PEAK_CALL_MANAGE
        if vt_peak_call_shared_history(girl) and not (girl.pregnant and girl.player_knows_pregnant):
            return VT_PEAK_CALL_ASK
        return ""

    def vt_peak_call_willing(girl, player):
        # This is a voluntary arrangement. Affection and compassion can help
        # her feel comfortable, and fear makes her less likely to agree.
        score = 60 * girl.baby_desire + 35 * girl.affection - 30 * girl.fear + 50 * player.compassion
        return score >= 4500

    def vt_peak_call_shared_history(girl):
        return vt_history_level(girl) > 0 or girl.get_tracked_action_count(["handjob", "finger_pussy"]) > 0

    def vt_peak_call_spontaneous_chance(girl):
        return max(0, min(35, 12 + (girl.affection - girl.fear) // 4))

    def vt_peak_call_kind(girl, day=None, check_peak=True):
        if girl.pregnant or girl.just_had_baby or girl.unavailable_for_calls:
            return None
        if check_peak and girl.days_from_ideal_fertility(with_direction=True) != 0:
            return None
        agreement = vt_peak_call_agreement(girl)
        if agreement is True:
            bucket = (getattr(girl, "mod_data", None) or {}).get("elkrose_vt", {})
            since = bucket.get("peak_day_call_since", -1)
            if since < (time_manager.total_days if day is None else day):
                return "planned"
            return None
        # Prior saves recorded a pregnancy discussion without an agreement.
        if agreement is None and not getattr(girl, "has_discussed_pregnancy_before", False) and vt_peak_call_shared_history(girl):
            return "spontaneous"
        return None

    def vt_peak_call_roster():
        # Use the same student and alumni households as the regular phone list.
        return {actor.id: actor for girl in academy.girl_manager.get_interactable_girls()
                for actor in (girl, girl.mother) if actor is not None}

    def vt_peak_call_minute():
        return time_manager.hour * 60 + time_manager.minute

    def vt_peak_call_attempted(girl, day):
        bucket = (getattr(girl, "mod_data", None) or {}).get("elkrose_vt", {})
        return bucket.get("peak_day_last_attempt") == day

    def vt_peak_call_tick_chance(girl, elapsed):
        # Keep the original chance over a full daytime window. Shorter time
        # advances get proportionally smaller odds without rewarding extra ticks.
        daily = vt_peak_call_spontaneous_chance(girl) / 100.0
        window = VT_PEAK_CALL_END - VT_PEAK_CALL_START
        fraction = min(max(0, elapsed), window) / float(window)
        return 1.0 - (1.0 - daily) ** fraction

    def vt_peak_call_message(key):
        return next((message for message in store.vt_peak_call_voicemails
                     if (message["day"], message["id"]) == key), None)

    def vt_peak_call_leave_voicemail(girl, kind, day, minute):
        if vt_peak_call_message((day, girl.id)) is not None:
            return
        store.vt_peak_call_voicemails.append({
            "day": day, "minute": minute, "id": girl.id, "kind": kind,
            "name": girl.get_display_name(), "line": vt_voice(girl, VT_PEAK_CALL_VOICEMAIL_LINES[kind]),
            "read": False, "returned": False,
        })

    def _vt_peak_call_ring():
        active = store.vt_peak_call_open
        if active is None or active[0] != "ring":
            return None
        # Prototype saves didn't include the time of the call.
        incoming = active[1]
        return incoming if len(incoming) == 4 else incoming + (VT_PEAK_CALL_END,)

    def _vt_peak_call_miss_ring(roster):
        girl_id, kind, _, minute = _vt_peak_call_ring()
        girl = roster.get(girl_id)
        if girl is not None:
            vt_peak_call_leave_voicemail(girl, kind, store.vt_peak_call_day, minute)
        store.vt_peak_call_open = None

    def vt_peak_call_finish_day(roster):
        day = store.vt_peak_call_day
        if _vt_peak_call_ring():
            _vt_peak_call_miss_ring(roster)
        for entry in store.vt_peak_call_queue:
            girl_id, kind = entry[:2]
            girl = roster.get(girl_id)
            if girl is not None and vt_peak_call_kind(girl, day=day, check_peak=False) == kind:
                if not vt_peak_call_attempted(girl, day):
                    vt_girl_bucket(girl)["peak_day_last_attempt"] = day
                    minute = entry[2] if len(entry) > 2 else VT_PEAK_CALL_END
                    vt_peak_call_leave_voicemail(girl, kind, day, minute)
        store.vt_peak_call_queue = []
        store.vt_peak_call_open = None

    def vt_collect_peak_day_calls(roster=None):
        today = time_manager.total_days
        if store.vt_peak_call_day == today:
            return
        if roster is None:
            roster = vt_peak_call_roster()
        vt_peak_call_finish_day(roster)
        planned = []
        for girl_id, girl in sorted(roster.items()):
            if vt_peak_call_kind(girl) == "planned" and not vt_peak_call_attempted(girl, today):
                planned.append((girl_id, "planned", renpy.random.randint(VT_PEAK_CALL_PLANNED_START, VT_PEAK_CALL_END)))
        store.vt_peak_call_queue = sorted(planned, key=lambda call: call[2])
        store.vt_peak_call_last_minute = VT_PEAK_CALL_START
        store.vt_peak_call_voicemails = [message for message in store.vt_peak_call_voicemails
                                        if today - message["day"] < VT_PEAK_CALL_MAIL_DAYS]
        store.vt_peak_call_day = today

    def vt_peak_call_migrate_schedule(roster, now):
        # Saves from the earlier local prototype used two-field queues and a
        # single daily ring flag. Keep its in-progress call and missed callers.
        day = store.vt_peak_call_day
        active = store.vt_peak_call_open
        if active is not None and active[0] == "ring" and len(active[1]) == 3:
            girl_id, kind, name = active[1]
            minute = min(now, VT_PEAK_CALL_END)
            store.vt_peak_call_open = ("ring", (girl_id, kind, name, minute))
            if girl_id in roster:
                vt_girl_bucket(roster[girl_id])["peak_day_last_attempt"] = day
        planned = []
        for entry in store.vt_peak_call_queue:
            if len(entry) == 3:
                planned.append(entry)
                continue
            girl_id, kind = entry
            girl = roster.get(girl_id)
            if girl is None or vt_peak_call_attempted(girl, day):
                continue
            if vt_girl_bucket(girl).get("peak_day_last_ring") == day:
                vt_girl_bucket(girl)["peak_day_last_attempt"] = day
                vt_peak_call_leave_voicemail(girl, kind, day, min(now, VT_PEAK_CALL_END))
            else:
                planned.append((girl_id, kind, min(now, VT_PEAK_CALL_END)))
        store.vt_peak_call_queue = sorted(planned, key=lambda call: call[2])
        store.vt_peak_call_last_minute = max(VT_PEAK_CALL_START, min(now, VT_PEAK_CALL_END))

    def vt_peak_call_gameplay():
        # The overlay also runs during new-game initialization and loading.
        return (not main_menu and not getattr(renpy.context(), "_menu", False)
                and getattr(store, "time_manager", None) is not None
                and getattr(store, "player", None) is not None
                and getattr(getattr(store, "academy", None), "girl_manager", None) is not None
                and renpy.get_screen("loading_progress") is None)

    def vt_peak_call_map_open():
        return (vt_peak_call_gameplay()
                and renpy.get_screen("map_navigation_menu", layer="master") is not None
                and not time_manager.is_time_locked
                and not any(getattr(store, flag, False) for flag in (
                    "is_during_exam", "is_during_sex_interaction", "is_during_home_visit",
                    "is_during_shoot", "current_event"))
                and all(renpy.get_screen(name) is None for name in (
                    "say", "choice", "confirm", "confirm_user_choice", "phone_screen",
                    "home_visit_call_menu", "home_visit_sort_menu",
                    "vt_peak_call_phone", "vt_peak_call_conversation")))

    def vt_peak_call_late_night():
        return getattr(time_manager, "waited_past_midnight", False) and time_manager.hour < 7

    def _vt_peak_call_pending_ring():
        # Travel can queue a ring on the map, then advance past the capped
        # clock cursor before the phone has a chance to appear.
        return _vt_peak_call_ring() is not None and renpy.get_screen("vt_peak_call_phone") is None

    def vt_peak_call_needs_tick():
        if vt_peak_call_late_night():
            return (store.vt_peak_call_day != time_manager.total_days
                    and bool(store.vt_peak_call_queue or store.vt_peak_call_open))
        if store.vt_peak_call_day != time_manager.total_days or store.vt_peak_call_last_minute < 0:
            return True
        now = vt_peak_call_minute()
        return ((now > VT_PEAK_CALL_END and _vt_peak_call_pending_ring())
                or min(now, VT_PEAK_CALL_END) > store.vt_peak_call_last_minute
                or any(len(entry) == 2 or entry[2] <= now for entry in store.vt_peak_call_queue))

    def vt_peak_call_tick(from_overlay=False, elapsed_hint=0):
        if not vt_peak_call_gameplay() or not vt_peak_call_needs_tick():
            return
        # Time advancement can happen inside a scene or the map's call_screen.
        # Only the map may present a ring. Other due calls become voicemail.
        on_map = vt_peak_call_map_open()
        if from_overlay or on_map:
            renpy.retain_after_load()
        roster = vt_peak_call_roster()
        if vt_peak_call_late_night():
            vt_peak_call_finish_day(roster)
            return
        today = time_manager.total_days
        first_day = store.vt_peak_call_day < 0
        vt_collect_peak_day_calls(roster)
        now = vt_peak_call_minute()
        if first_day:
            # Installing into an existing save should not roll for time that
            # elapsed before the feature was active.
            store.vt_peak_call_last_minute = max(VT_PEAK_CALL_START, min(now - elapsed_hint, VT_PEAK_CALL_END))
        if store.vt_peak_call_last_minute < 0:
            vt_peak_call_migrate_schedule(roster, now)
        elapsed = max(0, min(now, VT_PEAK_CALL_END) - max(store.vt_peak_call_last_minute, VT_PEAK_CALL_START))
        store.vt_peak_call_last_minute = max(store.vt_peak_call_last_minute, min(now, VT_PEAK_CALL_END))
        if _vt_peak_call_pending_ring() and (now > VT_PEAK_CALL_END or (elapsed and not on_map)):
            _vt_peak_call_miss_ring(roster)
        due = [entry for entry in store.vt_peak_call_queue if entry[2] <= now]
        store.vt_peak_call_queue = [entry for entry in store.vt_peak_call_queue if entry[2] > now]
        scheduled = {entry[0] for entry in due}
        if elapsed:
            for girl_id, girl in sorted(roster.items()):
                if girl_id in scheduled or vt_peak_call_attempted(girl, today) or vt_peak_call_kind(girl) != "spontaneous":
                    continue
                chance = vt_peak_call_tick_chance(girl, elapsed)
                if chance and renpy.random.random() < chance:
                    due.append((girl_id, "spontaneous", min(now, VT_PEAK_CALL_END)))
        can_ring = (store.vt_peak_call_open is None and on_map
                    and VT_PEAK_CALL_START <= now <= VT_PEAK_CALL_END)
        for girl_id, kind, minute in due:
            girl = roster.get(girl_id)
            if girl is None or vt_peak_call_attempted(girl, today) or vt_peak_call_kind(girl) != kind:
                continue
            vt_girl_bucket(girl)["peak_day_last_attempt"] = today
            if can_ring:
                vt_girl_bucket(girl)["peak_day_last_ring"] = today
                store.vt_peak_call_open = ("ring", (girl_id, kind, girl.get_display_name(), minute))
                can_ring = False
            else:
                vt_peak_call_leave_voicemail(girl, kind, today, minute)

    def vt_peak_call_after_time_skip(hours=0, minutes=0):
        vt_peak_call_tick(elapsed_hint=hours * 60 + minutes)

    def vt_peak_call_restore():
        active = store.vt_peak_call_open
        if active is None or not vt_peak_call_map_open():
            return
        if active[0] == "ring":
            if vt_peak_call_needs_tick():
                vt_peak_call_tick(from_overlay=True)
                return
            incoming = _vt_peak_call_ring()
            girl_id, kind, _, _ = incoming
            girl = vt_peak_call_roster().get(girl_id)
            if girl is not None and vt_peak_call_kind(girl) == kind:
                renpy.show_screen("vt_peak_call_phone", incoming=incoming)
            else:
                store.vt_peak_call_open = None
        elif active[0] == "talk":
            vt_peak_call_show_conversation()
        elif active[0] in ("inbox", "message"):
            renpy.show_screen("vt_peak_call_phone")

    def vt_peak_call_close(screen_name):
        if renpy.get_screen(screen_name) is None:
            return
        renpy.retain_after_load()
        store.vt_peak_call_open = None
        renpy.hide_screen(screen_name)

    def vt_peak_call_send_to_voicemail():
        if _vt_peak_call_ring():
            renpy.retain_after_load()
            _vt_peak_call_miss_ring(vt_peak_call_roster())
            renpy.hide_screen("vt_peak_call_phone")

    def _vt_peak_call_talk():
        # Keep the saved tuple layout. Older calls only stored the display name.
        active = store.vt_peak_call_open
        if active is None or active[0] != "talk":
            return None
        if len(active) == 5:
            _, name, kind, opening, reply = active
            caller_id = meeting = None
        else:
            _, name, kind, opening, caller_id, meeting, reply = active
        return dict(name=name, kind=kind, opening=opening, caller_id=caller_id, meeting=meeting, reply=reply)

    def vt_peak_call_start_conversation(girl, kind, lines):
        renpy.retain_after_load()
        renpy.hide_screen("vt_peak_call_phone")
        line = vt_voice(girl, lines[kind])
        # The caller ID and meeting choice are saved only for the open call.
        store.vt_peak_call_open = ("talk", girl.get_display_name(), kind, line, girl.id, None, None)
        vt_peak_call_show_conversation()

    def vt_peak_call_show_conversation():
        talk = _vt_peak_call_talk()
        renpy.show_screen("vt_peak_call_conversation", talk["name"], talk["kind"], talk["opening"],
                          talk["reply"], meeting=talk["meeting"])

    def vt_peak_call_caller(talk):
        roster = vt_peak_call_roster()
        if talk["caller_id"] is not None:
            return roster.get(talk["caller_id"])
        # Never route a legacy call to an ambiguous name.
        matches = [girl for girl in roster.values()
                   if girl.get_display_name() == talk["name"]
                   and vt_peak_call_attempted(girl, time_manager.total_days)
                   and vt_peak_call_kind(girl) == talk["kind"]]
        return matches[0] if len(matches) == 1 else None

    def vt_peak_call_map_destination(label, list_name):
        if not label:
            return None, None, {}
        for location_id, data in database_map_locations.items():
            if data.get("location_label") == label:
                return location_id, location_id, data
        for location_id, data in database_mall_locations.items():
            if data.get("location_label") == label:
                return "mall", location_id, data
        floor = 0
        while globals().get("database_academy_locations_%d" % floor):
            for location_id, data in globals()["database_academy_locations_%d" % floor].items():
                if data.get("location_label") == label:
                    return "academy", location_id, data
            floor += 1
        # Subrooms such as the studio changing room share their parent's map pin.
        for map_id, preview in database_navigation_girl_previews.items():
            groups = preview.get("girls")
            if isinstance(groups, str):
                groups = (groups,)
            if map_id in database_map_locations and isinstance(groups, (list, tuple)) and list_name in groups:
                return map_id, None, {}
        return None, None, {}

    def vt_peak_call_where(girl):
        # (type, spoken location, map destination, entry label, hangout list)
        if girl is None or girl.unavailable_for_calls:
            return ("unavailable", "", None, None, None)
        if girl.is_currently_in_class():
            return ("busy", "in class at the academy", None, None, None)
        if girl.is_currently_at_work():
            return ("busy", "at work", None, None, None)
        for list_name, data in database_hang_out_locations.items():
            if girl.id not in (getattr(store, list_name, None) or ()):
                continue
            label = data.get("location_label")
            map_id, location_id, _ = vt_peak_call_map_destination(label, list_name)
            name = location_id or data.get("event_type")
            if not isinstance(name, str):
                return ("unavailable", "", None, None, None)
            where = ("in the academy " if map_id == "academy" else "at the ") + name.replace("_", " ")
            if label == "show_shoot_changing_room":
                where = "in the studio changing room"
            return ("public", where, map_id, label, list_name)
        if girl.is_currently_home():
            return ("home", "at home", None, None, None)
        return ("unavailable", "", None, None, None)

    def vt_peak_call_free_to_meet(girl):
        return (girl is not None and not girl.unavailable_for_calls
                and not girl.is_currently_at_work() and not girl.is_currently_in_class())

    def vt_peak_call_can_travel(girl, destination):
        kind, _, map_id, label, list_name = destination
        if kind == "home":
            return time_manager.hour < 18 and girl.is_available_at_home()
        if kind != "public" or map_id is None or not renpy.has_label(label):
            return False
        map_data = database_map_locations[map_id]
        checks = [map_data]
        if map_data.get("location_label") != label:
            _, _, location_data = vt_peak_call_map_destination(label, list_name)
            if location_data:
                checks.append(location_data)
        if not all(requirements_met(data.get(key, "True")) for data in checks
                   for key in ("unlock_requirements", "visit_requirements")):
            return False
        if not requirements_met(database_hang_out_locations[list_name].get("requirements", "True")):
            return False
        if map_id == "academy" and not player.been_to_pta and time_manager.is_pta_hours():
            return False
        # The stock preview temporarily advances the clock.
        waited = time_manager.waited_past_midnight
        try:
            return not time_manager.location_will_close_before_arriving(map_id)
        finally:
            time_manager.waited_past_midnight = waited

    def vt_peak_call_can_invite_home(girl, destination=None):
        if destination is None:
            destination = vt_peak_call_where(girl)
        return (destination[0] in ("home", "public") and not girl.invited_somewhere_today
                and can_hang_around(girl, ignore_time=True))

    def vt_peak_call_home_invitation_acceptance(girl, kind):
        # The call gives a temporary bonus to willingness to visit.
        # The private-time option at her arrival has its own acceptance check.
        base = girl.get_acceptance_by_name("allow_home_visit")
        return min(100, base + VT_PEAK_CALL_HOME_INVITE_BONUS.get(kind, 0))

    def vt_peak_call_meeting_reply(girl, reply, meeting):
        talk = _vt_peak_call_talk()
        caller_id = girl.id if girl else talk["caller_id"]
        renpy.retain_after_load()
        store.vt_peak_call_open = ("talk", talk["name"], talk["kind"], talk["opening"], caller_id, meeting, reply)
        vt_peak_call_show_conversation()

    def vt_peak_call_location_reply(girl, reply=None):
        destination = vt_peak_call_where(girl)
        can_travel = vt_peak_call_can_travel(girl, destination)
        can_invite = vt_peak_call_can_invite_home(girl, destination)
        if reply is None:
            kind, where = destination[:2]
            if kind == "busy":
                reply = "I'm %s right now. I'll have to finish up first." % where
            elif kind == "unavailable":
                reply = "I'm tied up right now. Can we catch up another time?"
            elif not can_travel:
                reply = "I'm %s, but I don't think you can get here in time." % where
            else:
                reply = vt_voice(girl, VT_PEAK_CALL_MEET_LINES).format(where=where)
        vt_peak_call_meeting_reply(girl, reply, {
            "stage": "location", "destination": destination,
            "can_travel": can_travel, "can_invite": can_invite,
        })

    def vt_peak_call_find():
        talk = _vt_peak_call_talk()
        if not talk or talk["reply"] is not None:
            return
        vt_peak_call_location_reply(vt_peak_call_caller(talk))

    def vt_peak_call_invite_home():
        talk = _vt_peak_call_talk()
        meeting = talk and talk["meeting"]
        if not meeting or meeting["stage"] != "location" or not meeting["can_invite"]:
            return
        girl = vt_peak_call_caller(talk)
        if not vt_peak_call_can_invite_home(girl):
            vt_peak_call_location_reply(girl, "I'm afraid I can't make it over right now.")
            return
        renpy.retain_after_load()
        girl.invited_somewhere_today = True
        if vt_peak_call_home_invitation_acceptance(girl, talk["kind"]) >= ACCEPTANCE_BREAK_POINTS.get("positive", 60):
            vt_peak_call_meeting_reply(girl, vt_voice(girl, VT_PEAK_CALL_HOME_YES), {"stage": "player_home"})
        else:
            reply = vt_voice(girl, VT_PEAK_CALL_HOME_NO) if meeting["can_travel"] else "I'd rather leave it for today. Let's catch up another time."
            vt_peak_call_location_reply(girl, reply)

    def vt_peak_call_depart():
        renpy.retain_after_load()
        store.vt_peak_call_open = None
        renpy.hide_screen("vt_peak_call_conversation")
        renpy.hide_screen("map_navigation_menu", layer="master")
        girls_with_events.clear()
        girl_hud_girls.clear()
        store.selected_girl = None
        time_manager.unlock()

    def vt_peak_call_go_to_caller():
        talk = _vt_peak_call_talk()
        meeting = talk and talk["meeting"]
        if not meeting or meeting["stage"] != "location" or not meeting["can_travel"]:
            return
        girl = vt_peak_call_caller(talk)
        destination = meeting["destination"]
        if destination != vt_peak_call_where(girl) or not vt_peak_call_can_travel(girl, destination):
            vt_peak_call_location_reply(girl)
            return
        kind, _, map_id, label, list_name = destination
        vt_peak_call_depart()
        if kind == "home":
            # We bypass the stock call menu, which normally resets these visit flags.
            is_mother = isinstance(girl, Mother)
            store.called_daughter = not is_mother
            store.prevent_home_visit_early_events = False
            store.selected_girl = girl
            store.daughter = girl.daughter if is_mother else girl
            store.mother = girl if is_mother else girl.mother
            store.call_started_from_computer = store.review_mother = False
            renpy.jump("home_visit_call_success_mother" if is_mother else "home_visit_call_success_girl")

        # Match map travel and keep the destination's hangout list through
        # the ordinary shuffle. Calls due during travel go to voicemail.
        if has_travel_time(map_id):
            time_manager.lock()
            try:
                time_manager.skip_time(minutes=max(0, get_travel_time_to_location(map_id) - 1),
                                       travel_location=label)
            finally:
                time_manager.unlock()
        if girl.id not in (getattr(store, list_name, None) or ()):
            renpy.notify("She had to leave before you arrived.")
        renpy.jump(label)

    def vt_peak_call_go_home():
        talk = _vt_peak_call_talk()
        meeting = talk and talk["meeting"]
        if not meeting or meeting["stage"] != "player_home":
            return
        girl = vt_peak_call_caller(talk)
        if not vt_peak_call_free_to_meet(girl):
            vt_peak_call_location_reply(girl, "Something's come up. I can't make it over after all.")
            return
        vt_peak_call_depart()
        # Both people need time to reach the house, even if the player is nearby.
        time_manager.lock()
        try:
            time_manager.skip_time(minutes=max(15, get_travel_time_to_location("home")), block_shuffle=True)
        finally:
            time_manager.unlock()
        store.global_previous_location_label = global_current_location_label
        store.global_current_location_label = "home"
        if not vt_peak_call_free_to_meet(girl):
            renpy.notify("She couldn't make it over after all.")
            store.selected_girl = None
            renpy.jump("home")
        unassign_girl_from_all_locations(girl.id, regen_outfit=False, regen_body_images=False)
        store.selected_girl = girl
        store.daughter = girl.daughter if isinstance(girl, Mother) else girl
        store.mother = girl if isinstance(girl, Mother) else girl.mother
        renpy.jump("vt_peak_call_player_home")

    def vt_peak_call_answer(girl_id, kind):
        incoming = _vt_peak_call_ring()
        if not incoming or incoming[:2] != (girl_id, kind):
            return
        girl = vt_peak_call_roster().get(girl_id)
        if girl is None or vt_peak_call_kind(girl) != kind:
            vt_peak_call_close("vt_peak_call_phone")
            return
        vt_peak_call_start_conversation(girl, kind, VT_PEAK_CALL_LINES)

    def vt_peak_call_show_inbox():
        renpy.retain_after_load()
        store.vt_peak_call_open = ("inbox",)
        renpy.show_screen("vt_peak_call_phone")

    def vt_peak_call_read(key):
        message = vt_peak_call_message(key)
        if message is not None:
            renpy.retain_after_load()
            message["read"] = True
            store.vt_peak_call_open = ("message", key)
            renpy.show_screen("vt_peak_call_phone")

    def _vt_peak_call_callback_caller(message):
        if not message or message["day"] != time_manager.total_days or message["returned"]:
            return None
        girl = vt_peak_call_roster().get(message["id"])
        if girl is not None and vt_peak_call_kind(girl) == message["kind"]:
            return girl
        return None

    def vt_peak_call_callback_available(message):
        return _vt_peak_call_callback_caller(message) is not None

    def vt_peak_call_callback(key):
        if store.vt_peak_call_open != ("message", key):
            return
        message = vt_peak_call_message(key)
        girl = _vt_peak_call_callback_caller(message)
        if girl is None:
            return
        renpy.retain_after_load()
        message["returned"] = True
        vt_peak_call_start_conversation(girl, message["kind"], VT_PEAK_CALL_RETURN_LINES)

    def vt_peak_call_message_time(message):
        day = "Today" if message["day"] == time_manager.total_days else "Day %d" % message["day"]
        return "%s %02d:%02d" % (day, message["minute"] // 60, message["minute"] % 60)

    def vt_peak_call_respond(reply):
        talk = _vt_peak_call_talk()
        if not talk or talk["reply"] is not None:
            return
        vt_peak_call_meeting_reply(None, reply, None)

    database_daily_updates["vt_peak_day_calls"] = vt_collect_peak_day_calls
    if vt_peak_call_after_time_skip not in database_post_skip_time_hooks:
        database_post_skip_time_hooks.append(vt_peak_call_after_time_skip)
    if "vt_peak_call_map_overlay" not in config.overlay_screens:
        config.overlay_screens.append("vt_peak_call_map_overlay")

label vt_peak_call_arrangement(girl):
    if vt_peak_call_agreement(girl) is True:
        player.character "About those calls we talked about…"
        menu:
            "Keep the arrangement":
                girl.character "Of course. I'll still let you know."
            "Ask her to stop the calls":
                player.character "Let's put those calls on hold."
                $ vt_peak_call_set_agreement(girl, False)
                girl.character "All right. If we want to talk about it later, we can."
    else:
        player.character "If you'd like to try for a baby with me, would you call me when the timing's right?"
        $ _vt_peak_agreed = vt_peak_call_willing(girl, player)
        $ vt_peak_call_set_agreement(girl, _vt_peak_agreed)
        $ _vt_peak_reply = vt_voice(girl, VT_PEAK_CALL_AGREE_LINES if _vt_peak_agreed else VT_PEAK_CALL_DECLINE_LINES)
        girl.character "[_vt_peak_reply]"
    return

label vt_peak_call_player_home:
    $ time_manager.lock()
    hide screen player_hud
    scene bg bedroom with dissolve
    if selected_girl.image_manager.has_fullbody_image():
        show expression fit_image_to_size(selected_girl.image_manager.get_fullbody_image(), 1500, 1500) as talker_body_image at dialogue_position
    selected_girl.character "I'm glad we could make some time to see each other."

label vt_peak_call_home_choices:
    if not vt_peak_call_free_to_meet(selected_girl):
        jump vt_peak_call_home_goodbye
    hide screen player_hud
    if selected_girl.image_manager.has_fullbody_image():
        show expression fit_image_to_size(selected_girl.image_manager.get_fullbody_image(), 1500, 1500) as talker_body_image at dialogue_position
    menu:
        "Spend some private time together" if selected_girl.get_acceptance_by_name("sex_interaction") >= ACCEPTANCE_BREAK_POINTS.get("positive", 60):
            $ time_manager.unlock()
            $ se_participants = [selected_girl]
            $ se_forced_sex = False
            $ se_use_generic_ending = True
            $ se_end_label = "park_discussion_invite_home_end_sex"
            $ se_remove_girls_from_location = False
            $ se_additional_webm_sub_tags = ["home"]
            jump start_sex_interaction
        "Talk for a while" if vt_small_talk_available(selected_girl):
            call vt_access_small_talk(selected_girl, "home") from _call_vt_peak_home_small_talk
            jump vt_peak_call_home_choices
        "End the visit":
            jump vt_peak_call_home_goodbye

label vt_peak_call_home_goodbye:
    if selected_girl is not None:
        selected_girl.character "Thanks for having me over. I'll see you later."
    hide talker_body_image
    $ selected_girl = None
    $ time_manager.unlock()
    jump home

style vt_peak_phone_button is button:
    xfill True
    background "#2a3040"
    hover_background "#424d66"
    padding (9, 6)

style vt_peak_phone_button_text is button_text:
    size 21
    idle_color "#e9edf8"
    hover_color "#ffffff"

screen vt_peak_call_map_overlay():
    if vt_peak_call_gameplay() and vt_peak_call_needs_tick():
        timer 0.15 action Function(vt_peak_call_tick, True)
    elif vt_peak_call_map_open():
        if vt_peak_call_open is not None:
            timer 0.15 action Function(vt_peak_call_restore)
        elif vt_peak_call_voicemails:
            $ _vt_unread = sum(not message["read"] for message in vt_peak_call_voicemails)
            textbutton ("Voicemail (%d)" % _vt_unread if _vt_unread else "Voicemail"):
                align (0.98, 0.26)
                background menu_background_dark
                text_size 22
                padding (14, 8)
                action Function(vt_peak_call_show_inbox)

screen vt_peak_call_phone(incoming=None):
    modal True
    zorder 80
    use phone_screen
    frame:
        align (0.5, 0.5)
        xsize 267
        padding (16, 18)
        background "#181824"
        vbox:
            style_prefix "vt_peak_phone"
            spacing 12
            if incoming:
                text "Incoming call" size 25 color "#ffffff"
                text incoming[2] size 25 color "#ffffff"
                textbutton "Answer" action Function(vt_peak_call_answer, incoming[0], incoming[1])
                textbutton "Send to voicemail" action Function(vt_peak_call_send_to_voicemail)
            elif vt_peak_call_open is not None and vt_peak_call_open[0] == "message":
                $ _vt_message = vt_peak_call_message(vt_peak_call_open[1])
                if _vt_message is not None:
                    text _vt_message["name"] size 25 color "#ffffff"
                    text vt_peak_call_message_time(_vt_message) size 17 color "#aeb8c7"
                    viewport:
                        ymaximum 275
                        mousewheel True
                        draggable True
                        text _vt_message["line"] size 22 color "#ffffff"
                    if vt_peak_call_callback_available(_vt_message):
                        textbutton "Call back" action Function(vt_peak_call_callback, vt_peak_call_open[1])
                    elif _vt_message["returned"]:
                        text "Call returned" size 17 color "#aeb8c7"
                    elif _vt_message["day"] != time_manager.total_days:
                        text "Callback window ended" size 17 color "#aeb8c7"
                    else:
                        text "Unavailable for a callback" size 17 color "#aeb8c7"
                textbutton "Back" action Function(vt_peak_call_show_inbox)
                textbutton "Close" action Function(vt_peak_call_close, "vt_peak_call_phone")
            else:
                text "Voicemail" size 25 color "#ffffff"
                viewport:
                    ymaximum 350
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 9
                        for _vt_message in sorted(vt_peak_call_voicemails, key=lambda message: (message["day"], message["minute"]), reverse=True):
                            $ _vt_caption = ("New: " if not _vt_message["read"] else "") + _vt_message["name"] + "\n" + vt_peak_call_message_time(_vt_message)
                            textbutton _vt_caption action Function(vt_peak_call_read, (_vt_message["day"], _vt_message["id"]))
                textbutton "Close" action Function(vt_peak_call_close, "vt_peak_call_phone")

screen vt_peak_call_conversation(caller_name, kind, opening, reply, meeting=None):
    modal True
    zorder 80
    use phone_screen
    frame:
        align (0.5, 0.5)
        xsize 267
        padding (16, 18)
        background "#181824"
        vbox:
            style_prefix "vt_peak_phone"
            spacing 14
            text caller_name size 25 color "#ffffff"
            if reply is None:
                text opening size 22 color "#ffffff"
                textbutton "I'll come find you.":
                    action Function(vt_peak_call_find)
                textbutton "I can't today.":
                    action Function(vt_peak_call_respond, "That's all right. I just wanted you to know." if kind == "planned" else "Another time, then. It was good to hear your voice.")
            else:
                text reply size 22 color "#ffffff"
                if meeting and meeting["stage"] == "player_home":
                    textbutton "Go home now" action Function(vt_peak_call_go_home)
                    textbutton "Cancel plans" action Function(vt_peak_call_close, "vt_peak_call_conversation")
                else:
                    if meeting and meeting["can_travel"]:
                        textbutton "Go there now" action Function(vt_peak_call_go_to_caller)
                    if meeting and meeting["can_invite"]:
                        textbutton "Invite her to my place" action Function(vt_peak_call_invite_home)
                    textbutton "Hang up" action Function(vt_peak_call_close, "vt_peak_call_conversation")
