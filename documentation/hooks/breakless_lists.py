# Allow lists to start right after a line of text, without a blank line in
# between, as on GitHub.
#
# Based on the mdx_breakless_lists extension
# (https://github.com/adamb70/mdx-breakless-lists): a preprocessor adds a blank
# line before such lists. Unlike that extension, it is registered with a
# priority lower than the "fenced_code_block" (25) and "html_block" (20)
# preprocessors, so that it runs after fenced code blocks and raw HTML blocks are
# stashed away and does not add blank lines inside them (e.g. in YAML lists).
#
# Other blocks are still raw text at this point, so a line that looks like a
# list item and follows a line of text gets a blank line added before it in:
# - indented code blocks (use fenced code blocks instead);
# - "$$" math blocks.
import re

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor

LIST_ITEM_RE = re.compile(r"^[ ]*(\d+\.|[*+-])[ ]+")
# Like on GitHub, an ordered list can only follow a line of text if it starts
# at 1, so that e.g. a wrapped line starting with "2024. " is not turned into a
# list.
LIST_START_RE = re.compile(r"^[ ]*(1\.|[*+-])[ ]+")


class BreaklessListsPreprocessor(Preprocessor):
    def run(self, lines):
        new_lines = []
        previous_was_list_item = False
        for line in lines:
            if LIST_ITEM_RE.match(line):
                if not previous_was_list_item and LIST_START_RE.match(line):
                    new_lines.append("")
                previous_was_list_item = True
            elif line == "":
                previous_was_list_item = False
            new_lines.append(line)
        return new_lines


class BreaklessLists(Extension):
    def extendMarkdown(self, md):
        md.preprocessors.register(BreaklessListsPreprocessor(md), "breakless_lists", 19)


def on_config(config):
    config.markdown_extensions.append(BreaklessLists())
    return config
