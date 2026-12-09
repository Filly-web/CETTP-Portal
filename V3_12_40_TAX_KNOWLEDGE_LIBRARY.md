# V3.12.40 – Tax Knowledge Library

- Digital library entrance with category bookshelves and designed book covers.
- Published article reading view and related-book navigation.
- Tax Compliance/Admin can create, edit, publish, feature and archive books.
- Search and category filtering.
- New `tax_library_books` table is created additively through existing `db.create_all()` safe schema check.
- All authenticated portal users can read published books; only Tax Compliance and Administrators can manage content.
- No manual SQL migration required; existing data and tables are retained.

Articles are stored as plain text with preserved line breaks. Attachments, rich-text editing, scheduled publication, bookmarks and reading analytics are not included in this release.
