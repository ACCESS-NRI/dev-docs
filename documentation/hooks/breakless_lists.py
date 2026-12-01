# Allow lists to start right after a line of text, without a blank line in
# between, as on GitHub.
#
# This uses the preprocessor from the mdx_breakless_lists extension, which adds
# a blank line before such lists. It is not added through "markdown_extensions"
# in mkdocs.yml, because there the preprocessor runs before fenced code blocks
# are processed and also adds blank lines inside code blocks (e.g. YAML lists).
# Registering it with a priority lower than the "fenced_code_block"
# preprocessor (25) makes it run after code blocks are stashed away.
from markdown.extensions import Extension
from mdx_breakless_lists.mdx_breakless_lists import BreaklessListsProcessor


class CodeSafeBreaklessLists(Extension):
    def extendMarkdown(self, md):
        md.preprocessors.register(
            BreaklessListsProcessor(md.parser), "breakless_lists", 24
        )


def on_config(config):
    config.markdown_extensions.append(CodeSafeBreaklessLists())
    return config
