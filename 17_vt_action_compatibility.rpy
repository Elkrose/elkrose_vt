# Action-scoped bridge. Frames contain primitive label/argument data and live only
# inside vt_action_compatibility_entry's dynamic parameter scope (including saves).
# Original label callbacks run naturally. No label definitions/AST nodes are replaced.
default _vt_compat_frame = None
default _vt_compat_direct = False
default _vt_compat_entry_override = None
default _vt_compat_entry_arguments = None
default _vt_compat_entry_action = None
default _vt_foreign_finish_active = ()

init -3 python:
    VT_FINISH_BASE_ACTIONS = {
        "face": "facial", "mouth": "creampie_mouth", "boobs": "cumshot_boobs",
        "thighs": "cumshot_thighs", "ass": "cumshot_ass", "pussy": "cumshot_pussy",
        "creampie_ass": "creampie_ass", "creampie_pussy": "creampie_pussy",
    }

    def vt_compat_entry_label(action_name):
        generic = "generic_action_" + action_name
        frame = getattr(store, "_vt_compat_frame", None)
        # A third-party wrapper may call back into VT before reaching its generic
        # action. Enter the generic action directly on that nested continuation.
        if frame and frame["original"] == generic and not frame["entered"]:
            return generic
        if store._vt_compat_entry_override is not None and store._vt_compat_entry_action == action_name:
            return store._vt_compat_entry_override
        return "sex_" + action_name if store._vt_compat_direct else generic

    def vt_finish_foreign_label(destination, direct=False):
        action_name = VT_FINISH_BASE_ACTIONS[destination]
        if direct:
            original = getattr(se_selected_sex_action, "vt_finish_original_label", None)
            expected = "sex_" + action_name
        else:
            original = database_cum_targets[destination].get("vt_finish_original_label")
            expected = "generic_action_" + action_name
        owned = (expected, "vt_withdrawal_finisher", "vt_direct_withdrawal",
                 "vt_direct_creampie_pussy", "vt_vaginal_finisher",
                 "vt_finish_target_" + destination, "vt_finish_direct_" + destination)
        if original and original not in owned and original not in store._vt_foreign_finish_active:
            return original
        return None

init 999 python:
    def vt_compat_stock_label(labels, name, filename):
        node = labels.get(name)
        if (isinstance(node, renpy.ast.Label)
                and node.filename.replace("\\", "/").endswith("scripts/generic_actions/" + filename)):
            return node
        return None

    def vt_compat_python_source(node):
        return str(node.code.source).strip() if isinstance(node, renpy.ast.Python) else None

    def vt_compat_wrapper_impact(wrapper):
        impacts = []

        def collect(node):
            code = "".join((vt_compat_python_source(node) or "").split())
            if code.startswith("apply_action_impacts("):
                impacts.append((node, code))

        # Locate the single effects call wherever the wrapper places it.
        wrapper.get_children(collect)
        if len(impacts) == 1 and impacts[0][1] == "apply_action_impacts(action_name)":
            return impacts[0][0]
        return None

    def vt_compat_wrapper_return_site(call, wrapper_name):
        if not isinstance(call, renpy.ast.Call) or call.expression or call.label != wrapper_name:
            return None
        site = tail = call.next
        # The original action must return after the wrapper, apart from inert nodes.
        while isinstance(tail, renpy.ast.Pass) or (isinstance(tail, renpy.ast.Label) and not tail.block):
            tail = tail.next
        if isinstance(tail, renpy.ast.Return) and tail.expression is None:
            return site.name
        return None

    def vt_register_action_compatibility():
        labels = renpy.game.script.namemap
        wrapper = vt_compat_stock_label(labels, "generic_action_wrapper", "generic_actions.rpy")
        impact = vt_compat_wrapper_impact(wrapper) if wrapper is not None else None
        entries, wrappers = {}, {}
        actions = tuple(VT_FINISH_BASE_ACTIONS.values()) + ("fuck_pussy",)
        for action in actions:
            label = "generic_action_" + action
            filename = "generic_actions_pussy.rpy" if action == "fuck_pussy" else "generic_actions_cum.rpy"
            node = vt_compat_stock_label(labels, label, filename)
            if node is None or not node.block:
                continue
            first = node.block[0]
            quoted_action = (repr(action), '"' + action + '"')
            if vt_compat_python_source(first) in tuple("apply_action_impacts(" + value + ")" for value in quoted_action):
                entries[first.name] = label
            elif impact is not None:
                site = vt_compat_wrapper_return_site(first, wrapper.name)
                if site is not None:
                    wrappers.setdefault(impact.name, {})[site] = (label, action)
        store._vt_compat_first_statements = entries
        store._vt_compat_wrapped_statements = wrappers
        registered = set(entries.values())
        registered.update(label for sites in wrappers.values() for label, _ in sites.values())
        unfamiliar = {"generic_action_" + action for action in actions} - registered
        if unfamiliar:
            renpy.log("VT MOD: action bridge left unfamiliar base label implementations untouched: " + str(sorted(unfamiliar)))

    def _vt_compat_statement_callback(statement):
        frame = getattr(store, "_vt_compat_frame", None)
        if statement != "python" or not frame or frame["entered"]:
            return
        context = renpy.game.context()
        original = store._vt_compat_first_statements.get(context.current)
        if original != frame["original"]:
            sites = store._vt_compat_wrapped_statements.get(context.current)
            if not sites:
                return
            returns = context.get_return_stack()
            # A shared effects statement belongs to this action only on its own call edge.
            if not returns or sites.get(returns[-1]) != (frame["original"], store.action_name):
                return
        # This statement follows the original Label.execute: argument binding and
        # BOTH ordinary label-callback mechanisms have already completed.
        frame["entered"] = True
        # A jump would interrupt statement observers registered after this one.
        # Complete that tail once, in its native order, before transferring.
        callbacks = config.statement_callbacks
        index = next(i for i, callback in enumerate(callbacks) if callback is _vt_compat_statement_callback) + 1
        while index < len(callbacks):
            callback = callbacks[index]
            index += 1
            if callback is not _vt_compat_statement_callback:
                callback(statement)
        for name in frame["base_args"]:
            if name in frame["body_args"]:
                frame["body_args"][name] = getattr(store, name)
        renpy.jump("vt_action_compatibility_body")

    vt_register_action_compatibility()
    if _vt_compat_statement_callback not in config.statement_callbacks:
        config.statement_callbacks.append(_vt_compat_statement_callback)

label vt_action_compatibility_entry(entry_label, original_label, body_label, body_args, base_args, _vt_compat_frame=None):
    $ _vt_compat_frame = {"original": original_label, "body": body_label, "body_args": dict(body_args), "base_args": dict(base_args), "entered": False}
    # Each accepted action really enters its original generic label. Observers may
    # call their own labels before its body; its first effects statement is bridged.
    if entry_label == _vt_compat_entry_override and _vt_compat_entry_arguments is not None:
        $ renpy.call(entry_label, **_vt_compat_entry_arguments)
    elif entry_label == original_label:
        $ renpy.call(entry_label, **base_args)
    else:
        $ renpy.call(entry_label)
    return

label vt_action_compatibility_body(_vt_compat_body_frame=None, _vt_compat_direct=False):
    $ _vt_compat_body_frame = _vt_compat_frame
    $ renpy.call(_vt_compat_body_frame["body"], **_vt_compat_body_frame["body_args"])
    return

label vt_finish_foreign_delegate(original_label, arguments=None, _vt_foreign_finish_active=(), destination=None, exposure_agreed=False, _vt_compat_entry_override=None, _vt_compat_entry_arguments=None, _vt_compat_entry_action=None):
    # Each foreign entry really runs. If it uses the common generic action, the
    # scoped bridge preserves VT's resolved effects/presentation without replaying it.
    $ _vt_foreign_finish_active = _vt_foreign_finish_active + (original_label,)
    $ _vt_compat_entry_override = original_label
    $ _vt_compat_entry_action = VT_FINISH_BASE_ACTIONS.get(destination)
    $ _vt_compat_entry_arguments = arguments
    if destination == "pussy":
        call vt_withdrawal_finisher(action_name=action_name, additional_subtags=additional_subtags, skip_descriptions=skip_descriptions, skip_responses=skip_responses)
    elif destination is not None:
        call vt_destination_finisher(destination, action_name=action_name, additional_subtags=additional_subtags, skip_descriptions=skip_descriptions, skip_responses=skip_responses, _vt_exposure_agreed=exposure_agreed)
    elif arguments is None:
        $ renpy.call(original_label)
    else:
        $ renpy.call(original_label, **arguments)
    return
