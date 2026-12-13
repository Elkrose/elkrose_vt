# Conversation context lasts only for this call, including save/load inside a topic.
# Existing topic labels own their dialogue, impacts, bargains and extra time costs.
default vt_small_talk_channel = None

init -3 python:
    VT_PHONE_SMALL_TALK_LABELS = (
        "vt_small_talk_affection", "vt_small_talk_corruption",
        "vt_small_talk_fear", "vt_small_talk_fear_lower",
        "vt_small_talk_naturism", "vt_small_talk_pregnancy",
        "small_talk_affection", "small_talk_corruption",
        "small_talk_fear", "small_talk_fear_lower", "small_talk_naturism",
    )

    def vt_small_talk_available(girl):
        if girl is None:
            return False
        history = actions_already_done.get(girl.id, [])
        return get_action_count("small_talk", history) < 2

    def vt_small_talk_options(girl, channel):
        context = {"girl": girl, "actions_already_done": actions_already_done.get(girl.id, [])}
        options = []
        for entry in database_small_talk_options:
            if channel == "phone" and entry[-1] not in VT_PHONE_SMALL_TALK_LABELS:
                continue
            requirements, filter_requirements, caption, target = vt_resolve_menu_option_entry(entry)
            if requirements_met(filter_requirements, girl, context):
                continue
            available = requirements_met(requirements, girl, context)
            options.append((caption, target if available else None))
        options.append(("Finish the call" if channel == "phone" else "Go back", "return"))
        return options

    def vt_register_small_talk_access():
        routes = (
            ("database_girl_home_visit_call_options", "vt_phone_small_talk", "girl"),
            ("database_girl_home_visit_call_alumni_options", "vt_phone_small_talk", "girl"),
            ("database_mother_home_visit_call_options", "vt_phone_small_talk", "girl"),
            ("database_mother_home_visit_call_alumni_options", "vt_phone_small_talk", "girl"),
            ("database_home_visit_daughter_discussion_options", "vt_home_daughter_small_talk", "girl"),
            ("database_home_visit_daughter_discussion_alumni_options", "vt_home_daughter_small_talk", "girl"),
            ("database_home_visit_mother_discussion_options", "vt_home_mother_small_talk", "mother"),
            ("database_home_visit_mother_discussion_alumni_options", "vt_home_mother_small_talk", "mother"),
        )
        for name, target, actor in routes:
            options = getattr(store, name, None)
            if options is not None and not any(entry[-1] == target for entry in options):
                options.append(("vt_small_talk_available(" + actor + ")",
                                "Small talk|Enough small talk for today", target))

    # Only narration in the existing small-talk sources is adapted for a phone call.
    # The original text remains authoritative for every other conversation context.
    VT_PHONE_SMALL_TALK_NARRATION = {
        "[selected_girl] seems guarded and keeps her distance.": "[selected_girl]'s answers are brief, her voice guarded.",
        "[selected_girl] seems to be warming up to you slightly.": "[selected_girl]'s voice begins to warm as you talk.",
        "[selected_girl] is becoming more engaged in the conversation.": "[selected_girl]'s replies grow more animated as the conversation continues.",
        "[selected_girl] is leaning in, clearly interested in what you're saying.": "[selected_girl] asks you to go on, clearly interested in what you're saying.",
        "[selected_girl] is completely focused on you, her eyes bright with interest.": "[selected_girl] listens closely, then answers with unmistakable enthusiasm.",
        "[selected_girl] looks at you with complete trust and affection.": "There is an easy warmth in [selected_girl]'s voice as she talks to you.",
        "[selected_girl] looks uncomfortable with the direction of the conversation.": "[selected_girl]'s voice grows hesitant as she hears where the conversation is going.",
        "[selected_girl] looks a little surprised but curious to hear more.": "[selected_girl] sounds surprised, then asks you to explain a little more.",
        "[selected_girl] looks intrigued, wanting to hear more.": "[selected_girl] sounds intrigued and encourages you to keep talking.",
        "[selected_girl] looks intrigued, her curiosity clearly piqued.": "The curiosity in [selected_girl]'s voice is unmistakable.",
        "[selected_girl] looks completely captivated by the conversation.": "[selected_girl] follows every word, her eager replies keeping the conversation moving.",
        "[selected_girl] looks at you with a mischievous, knowing smile.": "A mischievous note enters [selected_girl]'s voice.",
        "[selected_girl] looks confused and unbothered.": "[selected_girl] sounds puzzled, but your words do little to unsettle her.",
        "[selected_girl] looks slightly nervous but tries to hide it.": "[selected_girl] tries to sound composed, though a little uncertainty slips into her voice.",
        "[selected_girl] looks uncomfortable, her composure starting to crack.": "[selected_girl]'s answers become uneven as her composure starts to slip.",
        "[selected_girl] looks visibly worried and anxious.": "[selected_girl] sounds worried, with longer pauses between her answers.",
        "[selected_girl] looks frightened, her hands trembling slightly.": "A tremor enters [selected_girl]'s voice.",
        "[selected_girl] looks terrified and on edge.": "[selected_girl]'s voice is tight and unsteady, each pause strained.",
        "[selected_girl] looks slightly less nervous.": "[selected_girl]'s voice steadies a little as you talk.",
        "[selected_girl] looks visibly less worried and anxious.": "The worry in [selected_girl]'s voice begins to ease.",
        "[selected_girl] looks more relaxed around you.": "[selected_girl] sounds more relaxed as the conversation continues.",
        "[selected_girl] looks considerably more comfortable in your presence.": "[selected_girl]'s answers come more easily now.",
        "[selected_girl] looks relaxed and comfortable around you.": "[selected_girl] sounds at ease, letting the conversation unfold naturally.",
        "[selected_girl] looks uncomfortable and hesitant.": "[selected_girl] hesitates before answering, uncertainty clear in her voice.",
        "[selected_girl] looks intrigued, considering your words carefully.": "[selected_girl] pauses to consider your words before answering with interest.",
        "[selected_girl] looks intrigued and interested, leaning forward.": "[selected_girl] asks an interested follow-up, keeping you on the line.",
        "[selected_girl] looks completely at ease and engaged.": "[selected_girl] sounds completely at ease, readily sharing her thoughts.",
        "[selected_girl] looks completely at ease, her movements natural and fluid.": "The conversation with [selected_girl] flows easily, without any strain in her voice.",
    }

    def vt_small_talk_phone_text(text, filename):
        if getattr(store, "vt_small_talk_channel", None) != "phone":
            return text
        sources = ("vt_small_talk_affection.rpy", "vt_small_talk_corruption.rpy",
                   "vt_small_talk_fear.rpy", "vt_small_talk_naturism.rpy")
        path = filename.replace("\\", "/")
        if path.endswith("/elkrose_vt/dialogs/vt_small_talk_pregnancy.rpy"):
            if text == "I brought these prenatal vitamins if you need them.|Requires prenatal vitamins in your inventory":
                return "I brought these prenatal vitamins if you need them.|Requires an in-person conversation"
            if text == "You approach [selected_girl] to discuss pregnancy and family matters.":
                return "You bring up pregnancy and family matters with [selected_girl]."
            if text.startswith("[selected_girl]") and "as you approach" in text:
                # The existing branch has already selected her reaction. Describe what
                # can be heard, without another roll or any change to that decision.
                reaction = getattr(store, "previous_pregnancy_reaction", "neutral")
                desire = selected_girl.baby_desire
                if reaction == "positive":
                    if desire > 70:
                        return "[selected_girl]'s voice warms as she returns to your earlier conversation about starting a family."
                    if desire > 30:
                        return "[selected_girl] pauses thoughtfully before picking up your earlier conversation about pregnancy."
                    return "[selected_girl] tries to sound positive, though you can hear her reservations."
                if reaction == "negative":
                    if desire > 50:
                        return "There is interest in [selected_girl]'s voice, but she still sounds uncertain about your earlier discussion."
                    return "[selected_girl]'s answer is guarded; she is reluctant to revisit your earlier discussion."
                if desire > 60:
                    return "[selected_girl] sounds interested in taking your earlier conversation further."
                if desire < 30:
                    return "[selected_girl] hesitates before agreeing to hear you out again."
                return "[selected_girl] takes a moment to consider where your earlier conversation left off."
            if text == "[selected_girl] smiles warmly, her hand instinctively moving to her stomach if she's pregnant.":
                return "[selected_girl]'s voice takes on a familiar warmth as she tells you what has been on her mind."
            if text == "[selected_girl] looks thoughtful but hesitant, clearly wrestling with her feelings.":
                return "[selected_girl] answers slowly, the hesitation in her voice making her uncertainty clear."
            if text == "[selected_girl] takes a deep breath, looking nervous.":
                return "You hear [selected_girl] take a deep breath before she speaks."
            if text == "[selected_girl] looks uncomfortable, avoiding eye contact.":
                return "[selected_girl] hesitates, her voice uneasy as she finds the words."
            return text
        if not any(path.endswith("/elkrose_vt/dialogs/" + name) for name in sources):
            return text
        return VT_PHONE_SMALL_TALK_NARRATION.get(text, text)

init 999 python:
    vt_register_small_talk_access()
    if not getattr(config.say_menu_text_filter, "_vt_small_talk_access", False):
        _vt_small_talk_previous_text_filter = config.say_menu_text_filter
        def _vt_small_talk_text_filter(text):
            if _vt_small_talk_previous_text_filter is not None:
                text = _vt_small_talk_previous_text_filter(text)
            filename, _line = renpy.get_filename_line()
            return vt_small_talk_phone_text(text, filename)
        _vt_small_talk_text_filter._vt_small_talk_access = True
        config.say_menu_text_filter = _vt_small_talk_text_filter

label vt_access_small_talk(_vt_talk_actor, _vt_talk_channel="home", _vt_talk_choice=None, _vt_talk_result=None, _vt_talk_open=True):
    $ renpy.dynamic("selected_girl", "girl", "mother", "daughter", "menu_choice", "menu_options", "additional_context", "vt_small_talk_channel", "_vt_talk_image")
    $ selected_girl = _vt_talk_actor
    $ girl = _vt_talk_actor
    $ vt_small_talk_channel = _vt_talk_channel
    $ actions_already_done.setdefault(selected_girl.id, [])

    if _vt_talk_channel == "phone":
        show screen phone_screen
    elif selected_girl.image_manager.has_fullbody_image():
        $ _vt_talk_image = fit_image_to_size(selected_girl.image_manager.get_fullbody_image(), 1500, 1500)
        show expression _vt_talk_image as talker_body_image at dialogue_position

    while _vt_talk_open and vt_small_talk_available(selected_girl):
        $ _vt_talk_choice = renpy.display_menu(vt_small_talk_options(selected_girl, _vt_talk_channel))
        if _vt_talk_choice in (None, "return"):
            $ _vt_talk_open = False
            $ _vt_talk_result = None
        else:
            window hide
            $ actions_already_done[selected_girl.id].append(_vt_talk_choice)
            $ renpy.call(_vt_talk_choice)
            $ _vt_talk_result = _return
            if _vt_talk_result == "vt_preg_smalltalk_reenter":
                # A cancelled topic has neither the daily topic charge nor the dispatcher time cost.
                if actions_already_done[selected_girl.id] and actions_already_done[selected_girl.id][-1] == _vt_talk_choice:
                    $ actions_already_done[selected_girl.id].pop()
                $ _vt_talk_result = None
            else:
                $ actions_already_done.setdefault(selected_girl.id, []).append("small_talk")
                $ time_manager.skip_time(minutes=10)
                if isinstance(_vt_talk_result, str) or (_vt_talk_channel == "home" and time_manager.hour > 19):
                    $ _vt_talk_open = False
                if _vt_talk_result == "return":
                    $ _vt_talk_result = None

    if _vt_talk_channel == "phone":
        hide screen phone_screen
    else:
        hide talker_body_image
    return _vt_talk_result

label vt_home_daughter_small_talk:
    call vt_access_small_talk(selected_girl, "home")
    return _return

label vt_home_mother_small_talk:
    call vt_access_small_talk(selected_girl.mother, "home")
    return _return

label vt_phone_small_talk:
    call vt_access_small_talk(selected_girl, "phone")
    # The base phone dispatcher already owns the household's daily call flag.
    # Finish at the original caller without entering the home-visit success flow.
    if call_started_from_computer:
        if review_mother and not isinstance(selected_girl, Mother):
            $ selected_girl = selected_girl.mother
        elif not review_mother and isinstance(selected_girl, Mother):
            $ selected_girl = selected_girl.daughter
        jump save_girl_review_menu
    jump show_home_visit_call_menu
