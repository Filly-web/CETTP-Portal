CETTP V3.12.47 - Tax Tips Removal

Changes
- Removed the Tax Tips link from the authenticated portal sidebar.
- Removed Tax Tips browsing, article reader, and management routes.
- Removed Tax Tips user-facing templates.
- Left unrelated portal modules and navigation unchanged.

Database safety
- No database migration or data deletion was performed.
- The existing tax_library_books model/table is retained intentionally so previously stored Tax Tips content is not destructively removed.

Validation
- Python syntax compilation passed.
- ZIP integrity check passed.
- Confirmed no Tax Tips navigation link or tax-library route decorators remain.
- Production deployment and database behavior have not been tested.
