# Adding a new post by hand

The `williamjturkel/` folder is a plain Markdown blog. GitHub Pages turns each
`.md` file into a web page, so a new post is just a new file plus one line in
the index. (This note is in `_tools/`, which GitHub Pages does not publish.)

1. **Write the post.** Copy `_tools/post-template.md` to
   `williamjturkel/posts/YYYYMMDD-short-title.md`, for example
   `posts/20270115-notes-on-patent-mining.md`. The date in the file name is
   the post's date and sets its place in the list. Fill in the title (the
   first `# ` line), the date line and the text.
2. **Links.** Either write ordinary Markdown links, `[text](https://...)`, or
   follow the archive's style and use footnotes, `text[^1]` with
   ``[^1]: `https://...` `` at the bottom of the file.
3. **Pictures.** Put the file in `williamjturkel/images/` (name it after the
   post, for example `20270115-notes-on-patent-mining-1.jpg`) and include it
   with `![description](../images/20270115-notes-on-patent-mining-1.jpg)`.
4. **Add it to the index.** In `williamjturkel/README.md`, add a line at the
   top of the right year (start a new `## 2027` heading above the older
   years if needed):

       * Jan 15 &middot; [Notes on Patent Mining](posts/20270115-notes-on-patent-mining.md)

5. **Previous / Next links (optional).** At the bottom of the new post, add
   `Previous: [title](file.md)` pointing to the post before it, and add a
   matching `Next:` line to that older post.

Commit and push; the page appears at
`https://williamjturkel.net/williamjturkel/posts/YYYYMMDD-short-title` within a
minute or two.

## Or let the script do steps 4 and 5

With Python 3, `beautifulsoup4`, `lxml` and `markdownify` installed, run from
the repository root:

    python3 williamjturkel/_tools/build_wp_archive.py index   # README.md only
    python3 williamjturkel/_tools/build_wp_archive.py build   # README.md and Previous/Next links

`index` rebuilds the list from the files in `posts/` (title from the first
`# ` line, date from the file name). `build` also rewrites the archived
WordPress posts from the saved feed, so their Previous/Next links include
your new posts. It never changes the posts you added by hand, so their
Previous/Next lines stay as you wrote them. It never needs the network:
`fetch` and `images` were only for copying the old WordPress blog.
