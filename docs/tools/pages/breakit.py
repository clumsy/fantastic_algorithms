"""The "break it" switch of a demo: it shows the line that matters, and when it is ticked, strikes it out and puts the wrong
line beside it (style.css, .break-it). The demo's own script reads the checkbox, runs the broken version from the post's
core, and says what went wrong. Needs no script of its own."""
import html


def break_it(box, run, right, wrong):
    """box: the checkbox's id; run: what to call when it changes; right, wrong: the line of the pseudocode, and what it becomes"""
    return (f'<div class="break-it"><input type="checkbox" id="{box}" onchange="{run}"/> <label for="{box}">break it</label> '
            f'<code class="right">{html.escape(right)}</code> <span class="wrong">&rarr; <code>{html.escape(wrong)}</code></span></div>')
