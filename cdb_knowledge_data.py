#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CDB Workbench - Knowledge Base Data
====================================
Comprehensive Veeva CDB documentation enriched from official Veeva help pages.
Source: https://cdmshelp.veeva.com/gr/monitors/cdb/
"""

# ============================================================================
# KNOWLEDGE BASE - Comprehensive Topic Documentation
# ============================================================================

KNOWLEDGE_BASE = {

# ── GETTING STARTED ──────────────────────────────────────────────────────────

"navigation": {
    "title": "Navigating CDB Workbench",
    "keywords": ["navigate", "navigation", "access", "open", "launch", "start", "workbench",
                  "login", "log in", "get started", "studies page", "breadcrumb", "drawer",
                  "menu", "application switcher", "inactive", "archived", "last listing visited"],
    "content": """
NAVIGATING CDB WORKBENCH
=========================

WHAT IS CDB WORKBENCH?
  CDB Workbench is Veeva's data cleaning and reporting solution designed
  primarily for Lead Data Managers and Data Managers. It requires a Clinical
  DataBase (CDB) license.

HOW TO ACCESS CDB WORKBENCH:
  Step 1. Log into your Clinical Data vault
  Step 2. Click the "Workbench" tab in the primary navigation bar at the top
  Step 3. The Studies page opens with all your configured studies

![Studies page with Active/Inactive toggle](https://cdmshelp.veeva.com/gr/img/workbench/studies/active-archived.png)

STUDIES PAGE:
  - Lists all configured studies in your vault
  - Toggle between "Active" and "Inactive" studies using tabs
  - Use the search bar to filter studies as you type
  - Click "Last Listing Visited" to quickly return to your previous listing
  - Hover over a study name to see the Study menu

![Search studies functionality](https://cdmshelp.veeva.com/gr/img/workbench/studies/search-studies.png)

![Last Listing Visited link](https://cdmshelp.veeva.com/gr/img/workbench/studies/last-listing-visited.png)

NAVIGATION DRAWER (Left-side menu):
  The drawer provides access to three main sections:
    1. Studies   - Returns to the studies list (always accessible)
    2. Listings  - Opens after you select a study
    3. Queries   - Opens after you select a study
  Additional sections appear based on permissions:
    - Observations, Checks, Protocol Deviations, Views
    - Clean Patient Tracker, Dashboard
    - Import, Export, Deployments, Tools, Admin

![Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/navigation-drawer-listings-clinical-data.png)

BREADCRUMB MENU:
  - Appears at the top after selecting a study
  - Click any breadcrumb to navigate backward
  - Clicking the study name opens the Dashboard page

![Breadcrumb Menu navigation](https://cdmshelp.veeva.com/gr/img/workbench/breadcrumb-menu.png)

LISTINGS PAGE:
  Divided into two main sections:
  - Public Listings: All accessible listings including Core and custom listings
  - Private Listings: User-created private listings
  Each listing displays: Category, Associated Forms, Data Sheet with query results

![Listings from the Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/listings/navigation-drawer-listings-clinical-data.png)

![Listing header information](https://cdmshelp.veeva.com/gr/img/workbench/listings/header.png)

![Data Sheet view](https://cdmshelp.veeva.com/gr/img/workbench/listings/data-sheet.png)

CQL EDITOR ACCESS:
  From Core Listings, select "CQL Editor" from the Actions menu to open the
  query editor in a bottom panel.

![CQL Editor button](https://cdmshelp.veeva.com/gr/img/workbench/listings/cql-editor-button.png)

![CQL Editor panel](https://cdmshelp.veeva.com/gr/img/workbench/listings/cql-editor.png)

QUERIES PAGE:
  Displays Veeva EDC data queries with two filter states:
  - Outstanding: Opened, Answered, or Reopened statuses (default view)
  - Closed: Completed queries

![Queries from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/queries/navigation-drawer-queries-clinical-data.png)

![Outstanding or Closed selector](https://cdmshelp.veeva.com/gr/img/workbench/queries/outstanding-closed.png)

SORTING ON ANY PAGE:
  Step 1. Hover over any column header to reveal the filter icon
  Step 2. Click the icon and select Ascending or Descending
  Step 3. Click OK
  Note: Sort preferences do not persist after navigation.

![Sort menu for Listings page](https://cdmshelp.veeva.com/gr/img/workbench/listings/sort-listing-list.png)

APPLICATION SWITCHER:
  Use the Application Switcher in the top navigation to jump to:
    - Veeva EDC (for data entry and review, opens the Review tab)
    - Veeva Coder (for medical coding)

![Application Switcher](https://cdmshelp.veeva.com/gr/img/workbench/application-switcher-clinical-data.png)
"""
},

"search_favorite": {
    "title": "Search & Favorite Listings",
    "keywords": ["search", "find", "favorite", "favourites", "star", "bookmark", "quick access",
                  "magnifying glass", "type dropdown", "filter favorites"],
    "content": """
SEARCH & FAVORITE LISTINGS
============================

SEARCHING FOR A LISTING:
  Step 1. Click the Search button (magnifying glass icon) in top navigation
  Step 2. Select object types via Type dropdown (defaults to all)
  Step 3. Choose a Column to search (default: Title)
          Searchable columns: Title, Category, Objective, Description, Source
  Step 4. Enter search text (uses "contains" matching)
  Step 5. Click Search or press Enter
  Step 6. Click listing Title in Results section to open it
  Step 7. Click Close (X) to exit the Search panel

![Search button in top navigation](https://cdmshelp.veeva.com/gr/img/workbench/search-button.png)

![Select object types via Type dropdown](https://cdmshelp.veeva.com/gr/img/workbench/search-select-objects.png)

![Choose column to search](https://cdmshelp.veeva.com/gr/img/workbench/select-search-fields.png)

![Search results panel](https://cdmshelp.veeva.com/gr/img/workbench/search-results.png)

  LISTING TYPE ICONS IN RESULTS:
    playlist_add_check = Review Listings
    (core icon)        = Core Listings
    public             = Public Listings
    lock_outline       = Private Listings
    (PD icon)          = Protocol Deviation Listings

FAVORITING A LISTING:
  Step 1. Navigate to the desired listing
  Step 2. Click "Add to Favorites" button
  Step 3. The listing is saved to your Favorites menu

![Add to Favorites button](https://cdmshelp.veeva.com/gr/img/workbench/mark-as-favorite.png)

  TO ACCESS FAVORITES:
    Step 1. Click the Favorites icon in top navigation after selecting a Study
    Step 2. Filter list by object type using dropdown
    Step 3. Click the linked Object Name to open the listing

![Favorites menu](https://cdmshelp.veeva.com/gr/img/workbench/favorites-menu.png)

![Open a favorite listing](https://cdmshelp.veeva.com/gr/img/workbench/open-a-favorite.png)

![Filter favorites by type](https://cdmshelp.veeva.com/gr/img/workbench/filter-favorites-by-type.png)

  TO REMOVE A FAVORITE:
    Click "Remove from Favorites" on the listing, OR
    Click "Remove" in the Favorites menu

![Remove from Favorites](https://cdmshelp.veeva.com/gr/img/workbench/remove-from-favorites.png)

  Note: Favorites are available for listings, checks, and views.
"""
},

# ── LISTINGS ─────────────────────────────────────────────────────────────────

"listings_overview": {
    "title": "Listings Overview",
    "keywords": ["types of listings", "what is a listing", "listing types", "core listing", "system listing", "query listing", "overview", "restricted", "reference object"],
    "content": """
LISTINGS OVERVIEW
==================

Listings display your study data in customizable table format. The Listings
page is organized into four tabs:

  TAB         CONTENTS
  ────────────────────────────────────────────────────────────────
  Review      Custom listings with Review Enabled (data review workflow)
  Core        Auto-created listings (one per Form, generated during import)
  Public      Shared custom listings accessible to all users
  Private     Your personal custom listings (only you can see)

TYPES OF LISTINGS:

  CORE LISTINGS (Auto-generated):
    - One per Form, created automatically during data import
    - Default CQL: SELECT @HDR, * FROM source.filename
    - Show "Configured" badge if customized by Super Users
    - Cannot be deleted

  SYSTEM LISTINGS (Auto-generated):
    - Created for raw-type export packages
    - Include: Sys_Sites, Sys_Subjects, Sys_Events, Sys_Forms,
      Sys_ILB, Sys_Links, Sys_PD
    - Accessible via Export > Definitions (not on Listings page)

  QUERY LISTINGS (Auto-generated):
    - Centralized location for manual and system queries
    - Default listings per data source (EDC, Labs, etc.)
    - Three categories: Closed Queries, Outstanding Queries, Query Messages
    - Cannot be saved as public or private

  CUSTOM LISTINGS (User-created):
    - Created via CQL Editor or Listing Builder
    - Can be Public or Private
    - Can be Review Enabled for data cleaning workflows

  REFERENCE OBJECTS:
    - Non-clinical data with up to 4 defined keys
    - Max 35 columns per import file
    - Supports LEFT OUTER JOIN only
    - Use manifest file: "reference_manifest.json"

RESTRICTED DATA:
  - Requires "Restricted Data Access" permission to view
  - Granted by default to CDMS Lead Data Manager role
  - Blinded users cannot see:
    - Restricted Items in listings
    - Derived columns referencing restricted items
    - Core listings for restricted forms
    - Restricted source data
"""
},

"using_listings": {
    "title": "Using Listings",
    "keywords": ["use listing", "open listing", "view listing", "datasheet", "column", "pin",
                  "hide column", "unhide", "resize", "pagination", "cell detail", "highlight",
                  "csv", "download", "generate csv", "export listing", "form change log",
                  "download definition", "pop out", "expand grid", "review listing"],
    "content": """
USING LISTINGS - DETAILED GUIDE
=================================

FOUR LISTING TYPES:
  1. Core listings     - Auto-created during import (one per Form)
  2. Custom listings   - Modified CQL for customized data display
  3. Export listings    - Created within Export > Definitions
  4. Review listings   - Enable data review and known discrepancy creation

ACCESSING LISTINGS:
  Navigate via the Navigation Drawer menu or the Study menu.
  The Listings page has four tabs:
    - Review  (Review-enabled custom listings)
    - Core    (Auto-generated per Form)
    - Public  (Shared custom listings)
    - Private (User-created private listings)

![Listings from the Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/listings/navigation-drawer-listings-clinical-data.png)

![Listing tabs: Review, Core, Public, Private](https://cdmshelp.veeva.com/gr/img/workbench/listings/listing-tabs.png)

OPENING A LISTING:
  Click the listing Title to open it.
  Use "Last Listing Visited" link for quick access.

![Click listing Title to open](https://cdmshelp.veeva.com/gr/img/workbench/listings/click-title-to-open.png)

SORTING & FILTERING THE LISTINGS PAGE:
  Sortable/Filterable columns:
    Title, Category, Objective, Created On, Created By,
    Modified On, Modified By, Current Status (TST only),
    Modified In (TST only)

  To Sort:
    Step 1. Hover column header to show Sort & Filter button
    Step 2. Click Sort & Filter
    Step 3. Expand "Sort by" section
    Step 4. Select Ascending or Descending

![Sort Title Ascending](https://cdmshelp.veeva.com/gr/img/workbench/listings/sort-listings-page.png)

  To Filter:
    Step 1. Click Sort & Filter on column header
    Step 2. Expand "Condition" section
    Step 3. Select Operator (uses CQL comparison operators)
    Step 4. Enter static Value (YYYY-MM-DD format for dates)
    Step 5. Optional: Click Compare to compare column values
    Step 6. Click OK

![Compare button for column comparison](https://cdmshelp.veeva.com/gr/img/workbench/listings/compare-button.png)

![Filtered by comparison](https://cdmshelp.veeva.com/gr/img/workbench/listings/filtered-by-comparison.png)

  To Reset Filter: Open Sort & Filter menu > click Clear

COLUMN MANAGEMENT:
  Hide Columns:
    Step 1. Hover column header
    Step 2. Click "Hide Column"
    Step 3. Hidden columns shown by orange dotted line
    Step 4. Click "Unhide Columns" to restore
    Setting persists across the object and Study until manually unhidden.

![Hide/show columns interface](https://cdmshelp.veeva.com/gr/img/workbench/hide-show-columns.png)

LISTING HEADER INFORMATION:
  Displays: Category, Objective, Associated Forms, Last Modified date
  For configured core listings: "Last Applied Configuration on [Date]"
  For review listings: Last refreshed date, last reviewed date
  For custom listings: Last deployed date
  Click "Expand Grid" to hide header and see more data.
  Click "Collapse Grid" to restore header.

![Listing header for a form](https://cdmshelp.veeva.com/gr/img/workbench/listings/header.png)

![Expand Grid button](https://cdmshelp.veeva.com/gr/img/workbench/expand-grid-button.png)

DATASHEET:
  - Maximum 100 rows per page display
  - Use arrow buttons to navigate pages
  - Enter Page Number to jump directly
  - Maximum 1,000 rows viewable in UI (shows "1000+" if exceeded)
  - CSV downloads include ALL records if no filters applied

RESIZING COLUMNS:
  Hover between column headers, click and drag to adjust width.

DATA HIGHLIGHTING:
  Cells/rows highlight for:
  - Event Date with open/answered query
  - Event marked "Did Not Occur"
  - Form marked "Intentionally Left Blank"
  - Item marked "Intentionally Left Blank"
  - Item with open/answered query
  Hover highlighted cells to view missing data reason.

![Open Query highlight on Event Date](https://cdmshelp.veeva.com/gr/img/workbench/listings/event-date-cell-highlight.png)

![Did Not Occur highlight](https://cdmshelp.veeva.com/gr/img/workbench/listings/did-not-occur-highlight.png)

![Form Intentionally Left Blank highlight](https://cdmshelp.veeva.com/gr/img/workbench/listings/form-ilb-highlight.png)

![Item query highlight](https://cdmshelp.veeva.com/gr/img/workbench/listings/item-query-highlight.png)

CELL DETAILS PANEL:
  Step 1. Click any data cell to open the panel on the right
  Step 2. Panel shows: Subject ID, Event, Event Date, Item Name
  Step 3. Review statuses displayed (highlighted when complete):
          SDV, DMR, Signed, Frozen, Locked
  Step 4. Click Form Identifier link to view query in EDC Review tab
          (unavailable for third-party Event Date queries)

![Cell Details panel](https://cdmshelp.veeva.com/gr/img/workbench/listings/cell-details-panel.png)

![Click Form Identifier to open in EDC](https://cdmshelp.veeva.com/gr/img/workbench/listings/open-query-in-edc.png)

PIN COLUMNS:
  Default: Review column is always pinned.
  Step 1. Click the Pin Columns button
  Step 2. Select count of columns from left to pin (leftmost = 1)
  Step 3. Click outside menu to apply
  Rightmost pinned column shows bolded border.
  Settings persist across sessions but don't apply to other users.
  Column pins reset if CQL projection changes.

VIEW CQL WITHOUT OPENING A LISTING:
  Step 1. Navigate to Listings page
  Step 2. Hover listing Title (shows Listing menu with three dots)
  Step 3. Select "View CQL"
  Step 4. CQL Statement dialog displays with listing title
  Step 5. Click Close to exit

![Listing menu on hover](https://cdmshelp.veeva.com/gr/img/workbench/listings/listing-menu.png)

![View CQL action](https://cdmshelp.veeva.com/gr/img/workbench/listings/view-cql.png)

![CQL Statement dialog](https://cdmshelp.veeva.com/gr/img/workbench/listings/cql-dialog.png)

CQL EDITOR:
  Step 1. Navigate to a listing
  Step 2. From Actions menu, select "CQL Editor"
  Step 3. Editor opens in bottom half of browser window
  Step 4. Make statement changes (reference CQL Reference for syntax)
  Step 5. Click "Apply" to preview changes
  Step 6. System updates listing or displays error banner
  Step 7. Click "Reset" to restore saved statement
  Step 8. Click Close (X) to exit
  Tip: Click "Pop Out" to open editor in separate window.
  Tip: Drag the top orange edge to resize the editor panel.

![CQL Editor action button](https://cdmshelp.veeva.com/gr/img/workbench/listings/cql-editor-button.png)

![Apply button](https://cdmshelp.veeva.com/gr/img/workbench/listings/apply-button.png)

![Reset button](https://cdmshelp.veeva.com/gr/img/workbench/listings/reset-button.png)

GENERATING A CSV:
  Step 1. Open listing
  Step 2. From Listing menu, select "Generate CSV"
  Step 3. System creates job; notification appears bottom-left
  Step 4. Click the download link in the notification
  Note: CSV includes all data per the current CQL statement.
  Note: Set encoding to UTF-8 when opening in Excel.
  Shared: After any user generates CSV for a public listing, the
  Latest Download column on Listings page shows a download icon.

![Generate CSV action](https://cdmshelp.veeva.com/gr/img/workbench/listings/generate-csv-action.png)

![CSV generated notification](https://cdmshelp.veeva.com/gr/img/workbench/listings/csv-generated-notification.png)

![Tooltip for Latest Download CSV](https://cdmshelp.veeva.com/gr/img/workbench/listings/download-hover.png)

DOWNLOADING LISTING DEFINITION:
  Listing menu > "Download Definition"
  File format: "Vault ID-Study ID <Listing Name> Definition datetime.txt"

![Download Definition action](https://cdmshelp.veeva.com/gr/img/workbench/listings/download-definition-action.png)

FORM CHANGE LOG:
  Listing menu > "Form Change Log"
  System creates log file job; notification with download link appears.

![Form Change Log action](https://cdmshelp.veeva.com/gr/img/workbench/listings/form-change-log.png)
"""
},

"sort_filter": {
    "title": "Sort & Filter Listing Data",
    "keywords": ["sort", "filter", "ascending", "descending", "condition", "operator", "compare",
                  "reset", "order by", "where clause", "date filter", "mixed units", "string"],
    "content": """
SORT & FILTER LISTING DATA
============================

SORTING DATA:
  Step 1. Hover over the column header to reveal the Filter icon
  Step 2. Click the Filter icon to open the Sort & Filter menu
  Step 3. Under "Sort by," select Ascending (A-Z) or Descending (Z-A)
  Step 4. Click OK
  Step 5. Optional: Save the listing to preserve the sort order

![Sort & Filter menu](https://cdmshelp.veeva.com/gr/img/workbench/listings/sort-and-filter-menu.png)

  Important: Applying a sort via the menu automatically replaces the
  ORDER BY clause in the CQL statement.

  Limitation: Cannot sort columns within repeating Item Groups.
  For multi-column sort, use the CQL Editor: ORDER BY col1 ASC, col2 DESC

  TO RESET SORT:
    Open Sort & Filter menu > click "Reset"

![Reset the sort order](https://cdmshelp.veeva.com/gr/img/workbench/listings/reset-sort.png)

FILTERING DATA:
  Step 1. Hover over column header > click the Filter icon
  Step 2. Under "Condition," select an operator:

  OPERATOR          DESCRIPTION
  ────────────────────────────────────────────────
  =                 Equals
  !=                Not equals
  >                 Greater than
  <                 Less than
  >=                Greater than or equal
  <=                Less than or equal
  BETWEEN           Between two values
  IN                In a list of values
  NOT IN            Not in a list
  IS NULL           Value is empty/null
  IS NOT NULL       Value is not empty
  CONTAINS          Text contains substring
  DOES NOT CONTAIN  Text does not contain substring

  Step 3. Enter a value (optional, depends on operator)
  Step 4. (Optional) Click "Compare" to filter by column-to-column comparison
  Step 5. Click OK

![Filtered by comparison](https://cdmshelp.veeva.com/gr/img/workbench/listings/filtered-by-comparison.png)

![OK button to apply filter](https://cdmshelp.veeva.com/gr/img/workbench/listings/sort-and-filter-okay-button.png)

  Important: Workbench treats ALL data as strings for filtering.

  DATE FILTERING:
    - Equals operator requires YYYY-mm-dd format (e.g., 2020-04-24)
    - "Like" operator works with YYYY, mm, dd components only
      (does not work with month names)

  MIXED UNITS WARNING:
    When a column has mixed units, use the CQL Editor to filter
    the column instead of Sort & Filter.

  NOTES:
    - Filters ADD to the existing WHERE clause in the CQL
    - If you used both Sort & Filter menu AND CQL Editor to filter,
      Workbench resets filters to the WHERE clause of the last
      applied CQL statement

FILTER QUICK REFERENCE BY TYPE:

  NULL / NOT NULL (finding empty or non-empty cells):
    IS NULL     - Shows rows where the selected column has no value (empty)
    IS NOT NULL - Shows rows where the selected column has a value (non-empty)
    Steps:
      1. Hover column header > click Filter icon
      2. Under Condition, select "IS NULL" or "IS NOT NULL"
      3. No value entry needed (these are unary operators)
      4. Click OK
    Use cases:
      - Find subjects missing Event Dates (IS NULL on Event.Date)
      - Find rows with unanswered items (IS NULL on item column)
      - Find all rows that have data entered (IS NOT NULL)
      - Identify incomplete records for data cleaning
    CQL equivalent:
      WHERE column_name IS NULL
      WHERE column_name IS NOT NULL

  EQUALS / DOES NOT EQUAL:
    =  (Equals)        - Exact match against a value
    != (Does Not Equal) - Excludes exact matches
    Steps: Select operator > enter exact value > OK
    Date format: YYYY-MM-DD (e.g., 2020-04-24)

  LESS THAN / GREATER THAN:
    <  (Less Than)     - Values below threshold
    >  (Greater Than)  - Values above threshold
    <= (Less Than or Equal To)
    >= (Greater Than or Equal To)
    Note: Workbench treats all data as strings, so numeric
    comparisons may behave unexpectedly. Use CQL for precise
    numeric filtering.

  IN / BETWEEN:
    IN        - Match any value in a comma-separated list
              Example: IN (0001, 0002, 0003)
    BETWEEN   - Range check between two values (inclusive)
              Example: BETWEEN 2020-01-01 AND 2020-12-31

  CONTAINS / DOES NOT CONTAIN (text search, case-insensitive):
    CONTAINS          - Column value includes the search text
    DOES NOT CONTAIN  - Column value does not include the search text

  STARTS WITH / ENDS WITH (text search, case-insensitive):
    Use in the CQL Editor WHERE clause:
      WHERE column_name CONTAINS 'text'
    Or use REGEXP for starts/ends with patterns.

  COLUMN COMPARISON:
    Click "Compare" button to filter where one column's value
    relates to another column's value (e.g., Start Date > End Date).

RESET ALL SORTING & FILTERING:
  Click the Reset button to return the listing to its last saved state
  across all columns.

![Reset button](https://cdmshelp.veeva.com/gr/img/workbench/reset-button.png)

VIDEO TUTORIALS:
  Veeva provides video demonstrations for each filter type:
    - Filters: Null & Not Null
      https://cdmshelp.veeva.com/gr/videos/cdb/filters-null-not-null/
    - Filters: Equals & Does Not Equal
      https://cdmshelp.veeva.com/gr/videos/cdb/filters-equals-does-not-equal/
    - Filters: Less Than & Greater Than
      https://cdmshelp.veeva.com/gr/videos/cdb/filters-less-than-greater-than/
    - Filters: Less Than or Equal To & Greater Than or Equal To
      https://cdmshelp.veeva.com/gr/videos/cdb/filters-less-than-or-equal-to-greater-than-or-equal-to/
    - Filters: In & Between
      https://cdmshelp.veeva.com/gr/videos/cdb/filters-in-between/
    - Filters: Contains & Does Not Contain
      https://cdmshelp.veeva.com/gr/videos/cdb/filters-contains-does-not-contain/
    - Filters: Starts With & Ends With
      https://cdmshelp.veeva.com/gr/videos/cdb/filters-starts-with-ends-with/
"""
},

"actions_on_listings": {
    "title": "Performing Actions on Listings",
    "keywords": ["actions", "query action", "observation action", "batch", "cell details", "create query from listing", "close query batch", "quick query", "confirm value"],
    "content": """
PERFORMING ACTIONS ON LISTINGS
================================

REQUIRED PERMISSIONS:
  CDMS Lead Data Manager and CDMS Data Manager can perform all actions.
  Custom roles need these functional permissions:
    - Workbench Tab          - Access the Workbench application
    - API Access             - Access Vault EDC API (required for CDB)
    - Open Query             - Create new queries
    - Close Query            - Close queries
    - Answer 3rd Party Queries - Answer queries on 3PD data
    - Create Observation     - Create new observations
    - View Observation       - View observations
    - Close Observation      - Close observations
    - Reply Observation      - Reply to observations

QUERY ACTIONS:
  Queries track inquiries about Items and Event Dates.
  Eligible items: EDC Event Dates, EDC Form Items, Non-EDC Form Items.
  Batch limit: Up to 100 queries processed simultaneously.

  CREATING A SINGLE QUERY:
    Step 1: Click a data cell to open the Cell Details panel
    Step 2: Click "Create Query"
    Step 3: Choose type: Custom, Confirm Value, or Listing Defined

![Quick Query type selection](https://cdmshelp.veeva.com/gr/img/workbench/queries/quick-query-type.png)

    Step 4: Enter or modify the message
    Step 5: (Optional) Insert column data tokens via dropdown
    Step 6: Click "Save"

  CREATING BATCH QUERIES:
    Step 1: Select row checkboxes (or "Select All" for current page)
    Step 2: Click Queries dropdown > "Create"
    Step 3: Select column from "Create Query on" dropdown
    Step 4: Choose type and enter message
    Step 5: Click "Submit"

![Batch query creation](https://cdmshelp.veeva.com/gr/img/workbench/queries/open-query-batch.png)

  RESPONDING TO A QUERY:
    Step 1: Click cell containing query
    Step 2: Click "Answer Query"
    Step 3: Enter message > Click "Save"
    NOTE: Data Managers set status to Open; Site users set to Answered.

  CLOSING A SINGLE QUERY:
    Click cell > (optional comment) > Click "Close"

  CLOSING BATCH QUERIES:
    Select checkboxes > Queries > "Close" > select Event Date or Item > Close

![Close Query on dropdown](https://cdmshelp.veeva.com/gr/img/workbench/listings/close-query-on.png)

  QUICK QUERIES:
    Standardized messages for simplified querying. "Confirm Value" type
    is available automatically. Custom quick queries can be defined per listing.

OBSERVATION ACTIONS:
  Observations allow collaboration before generating formal queries.
  Visible wherever the Item is displayed (Core, Review, Custom listings).

  CREATING: Click cell > Observations tab > "Create Observation" > choose category

![Observations tab and button](https://cdmshelp.veeva.com/gr/img/workbench/observations-tab.png)

    Categories: Mismatch, Out of Range, or Unexpected

![Category dropdown](https://cdmshelp.veeva.com/gr/img/workbench/observations-category-individual.png)

  BATCH CREATING:
    Click "Observations" > choose category > click cells > "Apply" > "Submit"

![Batch observations - multiple cells](https://cdmshelp.veeva.com/gr/img/workbench/observations-multiple-cells.png)

  ASSIGNING: Observations page > click row > Reply > Assign > choose user > Save

![Assign observation to user](https://cdmshelp.veeva.com/gr/img/workbench/observations-assign-users.png)

  CLOSING: Click cell > "Close" > (optional message) > Save

![Close observation](https://cdmshelp.veeva.com/gr/img/workbench/observation-close-listing.png)

PROTOCOL DEVIATION ACTIONS:
  Created at Subject, Event, Form, or Item levels.

![PD cell details tabs](https://cdmshelp.veeva.com/gr/img/workbench/pd/cell-details-tabs.png)

![Create PD fields](https://cdmshelp.veeva.com/gr/img/workbench/pd/create-pd-fields.png)

  See topic "Protocol Deviations" for full details.

REVIEW LISTING ACTIONS:
  Set status: In Progress, Reviewed, Known Discrepancy, or Unreviewed
  Select checkboxes > "Set Status" > choose status > (optional reason) > Save

LIMITATIONS:
  - Cannot create/respond to/close queries on locked Items or Event Dates
  - Data listings with only header fields don't support queries
  - Cells referencing multiple Items won't open cell details panel
"""
},

"custom_listings": {
    "title": "Creating Custom Listings",
    "keywords": ["custom listing", "create listing", "new listing", "save as", "copy listing", "delete listing", "listing access", "public listing", "private listing"],
    "content": """
CREATING CUSTOM LISTINGS
==========================

There are two methods: the visual Listing Builder (no-code) or writing CQL.

METHOD 1: LISTING BUILDER (Recommended for beginners)
  Step 1:  Click "Create New" in the top menu > select "Listing"
  Step 2:  PROPERTIES: Drag properties to "Selected Properties"
           (Subject Name, Site Name, Event Name, Event Date, etc.)
  Step 3:  ITEMS: Drag Forms and Items you want to include
  Step 4:  ARRANGE: Reorder columns by dragging up/down
  Step 5:  ROWS: Select "By Subject" or "By Schedule" (default)
  Step 6:  COLUMNS: Select "Wide (Side by Side)" or "Stacked (Union)"
  Step 7:  ALIASES: Rename columns if desired
  Step 8:  SORT & FILTER: Add default sorting and filters
  Step 9:  Click "Preview" to verify (shows up to 25 records)
  Step 10: Click "Validate and Save"
  Step 11: Enter Title (must be unique), Category, Access (Public/Private),
           enable Review if desired, and Description
  Step 12: Click "Save"

METHOD 2: USING CQL (For experienced users)
  Step 1: Open any existing listing
  Step 2: Click "CQL Editor" from the Actions menu
  Step 3: Write or modify the CQL query
  Step 4: Click "Apply" to preview results
  Step 5: Listing menu > "Save As"
  Step 6: Enter Title, Category, Access, Review, Description > Save

ROW STRUCTURE OPTIONS:
  By Subject:  One row per subject with all visits combined.
               Schedule-related fields set to null.
  By Schedule: Separate row per visit (DEFAULT, most common).
               Recommended when schedule-related fields needed.

COLUMN STRUCTURE OPTIONS:
  Wide (Side by Side): Each column represents one unique item (DEFAULT)
  Stacked (Union):     Multiple items share a column (max 5 stacks)

EDITING A LISTING:
  Via Listing Builder: Open > "Modify" > make changes > "Validate and Save"
  Via CQL Editor: Open > "CQL Editor" > edit > "Apply" > Listing menu > "Save"
  Properties: Listing menu > "Properties" > "Edit" > update > "Save"

COPYING BETWEEN STUDIES:
  Open listing > Listing menu > "Copy to" > select target Study > "Copy"

![Copy to action](https://cdmshelp.veeva.com/gr/img/workbench/listings/copy-to-action.png)

  NOTE: Study design differences may mark listing invalid.

EDITING PROPERTIES:
  Listing menu > "Properties" > "Edit" > update > "Save"
  NOTE: Cannot edit properties of invalid listings (fix CQL first)

DELETING:
  Listings page > hover over Title > menu > "Delete Listing"

![Listing menu on hover](https://cdmshelp.veeva.com/gr/img/workbench/listings/listing-menu-hover.png)

![Delete Listing option](https://cdmshelp.veeva.com/gr/img/workbench/listings/delete-listing.png)

  NOTE: You cannot delete Core Listings or listings created by others

DOWNLOADING DEFINITION:
  Listing menu > "Download Definition" > saves .txt file

![Download Definition action](https://cdmshelp.veeva.com/gr/img/workbench/listings/download-definition-action.png)

FORM CHANGE LOG:
  Listing menu > "Form Change Log" > notification with download link

![Form Change Log](https://cdmshelp.veeva.com/gr/img/workbench/listings/form-change-log.png)

EXAMPLE CQL - DOSAGE LISTING:
  select @HDR.Subject, @HDR.Event.Name as Event, @HDR.Event.Date,
  dosing.actual_dose as Actual_Dose, dosing.dose_units as Units,
  dosing.dose_route as Route, dosing.dose_frequency as Frequency
  from EDC.Dosing
  where @Form.Status = 'submitted__v'

![Dosage listing example](https://cdmshelp.veeva.com/gr/img/workbench/listings/examples/dosage.png)
"""
},

"listing_builder": {
    "title": "Using the Listing Builder",
    "keywords": ["listing builder", "builder", "drag drop", "properties", "items", "arrange", "rows", "columns", "aliases", "stacked", "wide", "preview", "validate"],
    "content": """
USING THE LISTING BUILDER
===========================

The Listing Builder creates listings, checks, and views through a visual
interface without writing CQL. The process is identical for all three types.

GETTING STARTED:
  Step 1: Click "Create New" in the top navigation
  Step 2: Select: Listing, Check, or View

![Create New menu](https://cdmshelp.veeva.com/gr/img/workbench/listing-builder/create-new-menu.png)

  Step 3: The Listing Builder opens with the Properties section

STAGE 1: SELECT PROPERTIES & ITEMS
  PROPERTIES: Study-level metadata (@HDR, @Form, @ItemGroup)
    - Drag from Available Properties to Selected Properties
    - Search with the "Search for properties" field
    - Property count displays in the navigation

![Drag and drop properties](https://cdmshelp.veeva.com/gr/img/workbench/listing-builder/drag-drop-properties.gif)

![Search for items](https://cdmshelp.veeva.com/gr/img/workbench/listing-builder/search-for-items.png)

  ITEMS: Data collection items from forms
    - Click "Items" in the left menu
    - Drag entire Forms or expand to pick specific Items
    - Maximum 10 forms permitted
    - Expandable items reveal additional columns (imputed dates, SDTM, etc.)

  TO REMOVE: Click the "Remove" button next to any selected property/item

STAGE 2: DEFINE STRUCTURE
  ROWS:
    By Subject  - Single row per subject across events
    By Schedule - Separate rows per event (DEFAULT, recommended)

  COLUMNS:
    Wide (Side by Side) - One column per item (DEFAULT)
    Stacked (Union)     - Multiple items per column (up to 5 stacks)

  CREATING STACKS:
    Step 1: Select "Stacked (Union)" for column structure
    Step 2: Choose columns using identical data types
    Step 3: Click "Stack" to add additional rows
    Step 4: Click "Delete" to remove rows

STAGE 3: CONFIGURE DISPLAY
  ALIASES: Define column headers (equivalent to CQL "AS" clauses)
    - Must be unique at listing level
    - Recommended for stacked columns

  ARRANGE: Reorder columns via drag-and-drop
    - Use buttons: Move to Top, Move Up, Move Down, Move to Bottom

  SORT & FILTER: Add default sorting and filtering
    - Hover column header > Sort & Filter button
    - Multiple filters use AND logic

PREVIEW & SAVE:
  Step 1: Click "Preview" to display up to 25 records in a new window
  Step 2: Click "Validate and Save"
  Step 3: CDB checks for errors (warning icons appear if issues found)
  Step 4: Enter properties and click "Save"

MODIFYING AFTER CREATION:
  Click "Modify" on existing listing/check/view

![Modify button](https://cdmshelp.veeva.com/gr/img/workbench/listing-builder/modify-button.png)

  NOTE: Only objects created via Listing Builder can be modified in it.
  Objects created via CQL Editor must be modified in the CQL Editor.

![Validation error indicator](https://cdmshelp.veeva.com/gr/img/workbench/listing-builder/validation-error.png)
"""
},

# ── DATA QUALITY ─────────────────────────────────────────────────────────────

"queries": {
    "title": "Querying Data",
    "keywords": ["query", "queries", "open query", "close query", "answer query", "reply query", "batch query", "query status", "quick query", "confirm value", "query metrics", "external query"],
    "content": """
QUERYING DATA
==============

REQUIRED PERMISSIONS:
  Permission               Role that includes it
  ──────────────────────────────────────────────────────────
  Open Query               CDMS Lead Data Manager, CDMS Data Manager
  Close Query              CDMS Lead Data Manager, CDMS Data Manager
  Answer Query             CDMS Lead Data Manager, CDMS Data Manager
  Answer 3rd Party Queries CDMS Lead Data Manager
  View All CDB Query Listings  CDMS Lead Data Manager
  View Selected CDB Query Listings  CDMS Data Manager

ACCESSING QUERIES:
  Via Navigation Drawer or Study menu after selecting a Study.

![Queries from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/queries/navigation-drawer-queries-clinical-data.png)

![Queries from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/queries/study-menu-queries.png)

  Core query listings per source: Closed Queries, Outstanding Queries, Query Messages

![Core query listings](https://cdmshelp.veeva.com/gr/img/workbench/queries/core-query-listings.png)

QUERY TYPES:
  System   - Auto-generated by EDC Rules and CDB Checks
  Manual   - Created by users in EDC Review, Coder, or CDB Listings
  External - Created via CDB Query API or EDC Query API

QUERY STATUSES:
  Open -> Answered -> Closed (or Reopened)
  Responses from Data Managers set status to Open.
  Responses from Site users set status to Answered.

CELL DETAILS PANEL:
  Click any cell to open the panel. Drag top edge to resize.
  Click "Pop Out" for new window.

![Cell Details panel](https://cdmshelp.veeva.com/gr/img/workbench/queries/open-query-in-cell-details-panel.gif)

CREATING A SINGLE QUERY:
  Step 1: Open a data listing
  Step 2: Click the data cell you want to query
  Step 3: Click "Create Query" in the Cell Details panel
  Step 4: Choose type: Custom, Confirm Value, or Listing Defined
  Step 5: Enter/modify the message
  Step 6: (Optional) Insert column data tokens via dropdown
  Step 7: Click Save

CREATING BATCH QUERIES:
  Step 1: Select row checkboxes (up to 100 at once)
  Step 2: Click Queries dropdown > "Create"
  Step 3: Select column from "Create Query on"
  Step 4: Choose type and enter message
  Step 5: Click Submit

CLOSING A SINGLE QUERY:
  Click cell > (optional comment) > click "Close"

CLOSING BATCH QUERIES (from Query Listing):
  Select checkboxes > "Close Query" > (optional comment) > Save

CLOSING BATCH QUERIES (from Data Listing):
  Select checkboxes > "Close Query" > select Event Date or Item > Close

QUICK QUERIES:
  Standardized messages for simplified querying.
  "Confirm Value" type is available automatically.
  Custom quick queries can be defined per listing.

QUERY METRICS:
  Access via Grid View icon on Queries page.

![Query Metrics navigation](https://cdmshelp.veeva.com/gr/img/workbench/queries/query-metrics-navigation.png)

  Shows: total by source, by site, average age, re-query %.
  Broken down by: manual, system, external generation source.
  Metrics refresh daily on demand, once per 24-hour period.

EXTERNAL QUERIES:
  Queries from external vendors display:
  - OriginSystem (source system name)
  - OriginID (unique identifier)
  Visible in listings and CQL query properties.

EXPORTING QUERIES:
  Open query listing > Queries menu > "Generate CSV"

![Generate CSV menu](https://cdmshelp.veeva.com/gr/img/workbench/queries/generate-csv.png)

  In notification, click "CSV generated" to download

![CSV download notification](https://cdmshelp.veeva.com/gr/img/workbench/queries/csv-generated.png)

  CSV preserves applied sorting and filters.
"""
},

"checks": {
    "title": "Automating Queries with Checks",
    "keywords": ["check", "checks", "automated", "automate", "automated query", "query action", "pd action", "protocol deviation action", "undefined check", "create check"],
    "content": """
AUTOMATING QUERIES & PDs WITH CHECKS
=======================================

REQUIRED PERMISSIONS:
  Permission               Purpose
  ──────────────────────────────────────────────────────────
  Workbench Tab            Access Workbench
  Create/Modify/Delete Listing  Manage checks
  Public Access            Create public checks
  Edit CQL                 Modify CQL statements
  Manage Deployments       Deploy checks to production
  Restricted Data Access   View restricted data (if applicable)

ACCESSING CHECKS:
  Via Navigation Drawer or Study menu after selecting a Study.

![Checks from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/checks/study-menu.png)

![Checks from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/checks/navigation-drawer-checks-clinical-data.png)

  Two tabs: Automated (with actions) | Undefined (without actions)

![Automated and Undefined tabs](https://cdmshelp.veeva.com/gr/img/workbench/checks/tabs.png)

CREATING A CHECK:
  Step 1:  "Create New" > "Check"
  Step 2:  Drag Properties to "Selected Properties"
  Step 3:  Click "Items" > drag Forms and Items
  Step 4:  Click "Arrange" to reorder columns
  Step 5:  Click "Rows" > select By Subject or By Schedule
  Step 6:  Click "Columns" > select Wide or Stacked
  Step 7:  Click "Aliases" for custom column headers
  Step 8:  Click "Sort & Filter" > define criteria for which records
           should get a query (THIS IS THE KEY PART)
  Step 9:  Click "Preview" to verify
  Step 10: Click "Validate and Save"
  Step 11: Enter Title (unique), Short Title, Category, Description, Objective
  Step 12: Click "Save"

  ALTERNATIVE: Save an existing listing/view as a check:
    Open listing > menu > "Save As" > "Check"
    NOTE: Doesn't copy the query action (useful for reusing CQL)

ADDING AN AUTOMATED QUERY ACTION:
  Step 1: Go to Checks > Undefined tab
  Step 2: Click the check Title to open it
  Step 3: Actions menu > "Automated Query Action"
  Step 4: Select "Create Query on" (Item or Event Date)
  Step 5: Set "Exclude Items with Existing Queries":
          [ ] Manual    [ ] EDC System    [ ] Workbench Check
  Step 6: Enter the Query Message
  Step 7: (Optional) Insert column value tokens like {Systolic_BP}
  Step 8: Click Save

ADDING A PROTOCOL DEVIATION ACTION:
  Step 1: Checks > Automated tab > open check
  Step 2: Actions > "PD Action"
  Step 3: Fill in: Column, Exclude, Summary, Category,
          Date, Severity, SubCategory, Description
  Step 4: Click Submit

WHEN CHECKS RUN:
  - Immediately upon save
  - Every hour after that
  - Upon deployment to production

AUTO-CLOSE BEHAVIOR:
  When data is corrected and no longer meets criteria, CDB automatically
  closes the associated query. If you DELETE the check, all outstanding
  queries from that check are closed.

EDITING A CHECK:
  Via Listing Builder: Open > "Modify" > changes > "Validate and Save"
  Via CQL Editor: Open > Actions > "CQL Editor" > edit > "Apply"
  Properties: Open > menu > "Properties" > "Edit" > "Save"

DELETING A CHECK:
  Hover over Title > Check menu > "Delete" > enter Reason > "Delete"
  WARNING: All outstanding queries created by this check will be closed.

GENERATING CSV:

![Generate CSV action](https://cdmshelp.veeva.com/gr/img/workbench/checks/generate-csv-action.png)

  Open check > menu > "Generate CSV" > download from notification

![CSV generated notification](https://cdmshelp.veeva.com/gr/img/workbench/checks/csv-generated-notification.png)

FORM CHANGE LOG:
  Check menu > "Form Change Log" > download from notification

![Form Change Log](https://cdmshelp.veeva.com/gr/img/workbench/checks/form-change-log.png)
"""
},

"views": {
    "title": "Creating & Browsing Views",
    "keywords": ["view", "views", "create view", "virtual table", "browse view", "edit view", "delete view", "save as view"],
    "content": """
CREATING & BROWSING VIEWS
===========================

Views are reusable virtual tables based on CQL statements. They combine forms
into View Listings and always display current data with query access.

REQUIRED PERMISSIONS:
  Browse View          - Access Views tab and browse views
  Create View          - Create new views
  Modify View          - Edit existing views
  Delete View          - Remove views
  Restricted Data Access - View restricted data (if applicable)
  Default role: CDMS Super User

USE CASES FOR VIEWS:
  - Restricting data access with predetermined row/column security
  - Hiding complex multi-table join logic
  - Renaming columns within a specific context
  - Storing complex CQL for reuse in multiple listings
  - Simplifying multi-table selections for other users
  - Combining multiple forms (e.g., AE + SAE into one view)

ACCESSING VIEWS:
  Navigate via Navigation Drawer or Study menu.

![Views from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/views/navigation-drawer-views-clinical-data.png)

![Views from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/views/views-study-menu.png)

CREATING FROM LISTING BUILDER:
  Create New > Listing > configure properties/items > "Validate and Save"
  Enter: Title (no spaces, must be unique), Short Title, Category, Description

CREATING FROM EXISTING LISTING:
  Open listing > Listing menu > "Save as View"

![Save as View option](https://cdmshelp.veeva.com/gr/img/workbench/views/save-as-view.png)

  Enter: Title (no spaces, unique) > Save

![Save as View dialog](https://cdmshelp.veeva.com/gr/img/workbench/views/save-as-view-dialog-filled.png)

CQL LIMITATIONS FOR VIEWS:
  Cannot use: SELECT *, UnPivot(), duplicate aliases
  Cannot reference a View inside another View
  @Form attributes limited to @Form.SeqNbr in projection
  @ItemGroup attributes limited to @ItemGroup.SeqNbr in projection

BROWSING VIEWS:
  Navigate via Navigation Drawer or Study menu.
  Views tab shows: Title, Category, Created On/By, Modified On/By
  Open a view by clicking its Title or hover > menu > "Open"
  Datasheet shows up to 50 rows per page.

EDITING:
  Via Listing Builder: Open > "Modify" > changes > "Validate and Save"
  Via CQL Editor: Open > Actions > "CQL Editor" > edit > "Apply" > Save

![CQL Editor action](https://cdmshelp.veeva.com/gr/img/workbench/views/cql-editor-action.png)

  Properties: Open > View menu > "Properties" > "Edit" > "Save"

![Edit Properties](https://cdmshelp.veeva.com/gr/img/workbench/views/edit-properties.png)

COPYING: View menu > "Save As" > enter new Title > Save

![Save As option](https://cdmshelp.veeva.com/gr/img/workbench/views/save-as.png)

DELETING: View menu > "Delete" > Confirm

![Delete view](https://cdmshelp.veeva.com/gr/img/workbench/views/delete.png)

  WARNING: Deleting makes referencing listings/exports Invalid.

GENERATING CSV: Open view > View menu > "Generate CSV" > download

PIN COLUMNS:
  Click push_pin Columns > select number of columns to pin from left.
  Pinned columns stay visible when scrolling right.
"""
},

"review_listings": {
    "title": "Review Listings",
    "keywords": ["review", "review listing", "review enabled", "reviewed", "in progress", "known discrepancy", "unreviewed", "mark as reviewed", "delta", "change flag"],
    "content": """
REVIEW LISTINGS
=================

Review Listings track data cleaning progress per row. Once a listing is
Review Enabled, it becomes a Review Listing in the Review tab.

REVIEW STATUSES:
  Status              Description
  ──────────────────────────────────────────────────────────
  No Review           No review completed or review was cleared
  In Progress         Review is currently underway
  Reviewed            Review complete with no known discrepancies
  Known Discrepancy   User created a known discrepancy against a data point
  Unreviewed          User marked row as unreviewed

ENABLING REVIEW:
  Open listing Properties > Edit > Toggle Review to Enabled > Save

![Enable Review toggle](https://cdmshelp.veeva.com/gr/img/workbench/listings/enable-review.png)

  WARNING: Disabling review removes ALL statuses and Known Discrepancies.

MARKING ROWS (Single):
  Click Review column > select status > (optional reason) > Save

![Review status actions](https://cdmshelp.veeva.com/gr/img/workbench/listings/show-review-actions.gif)

![Review reason field](https://cdmshelp.veeva.com/gr/img/workbench/listings/review-reason.png)

  Mark as In Progress: update icon

![Mark as In Progress](https://cdmshelp.veeva.com/gr/img/workbench/listings/mark-as-in-progress.png)

  Mark as Unreviewed: not_listed_location icon

![Mark as Unreviewed](https://cdmshelp.veeva.com/gr/img/workbench/listings/mark-as-unreviewed.png)

MARKING ROWS (Batch):
  Select checkboxes (or Select All) > "Set Status" > choose status >
  (optional reason) > Save

![Select rows for review](https://cdmshelp.veeva.com/gr/img/workbench/listings/review-select.png)

![Set review status](https://cdmshelp.veeva.com/gr/img/workbench/listings/review-set-reviewed-status.png)

CHANGE INDICATOR (Delta Icon):
  A triangle icon appears when data changed after review status was applied.

![Delta icon](https://cdmshelp.veeva.com/gr/img/workbench/listings/delta-icon-review-listings.png)

  The Review Change Flag is set to "Y" for the record.
  To dismiss: Click the icon > X > Save

![Dismiss data change](https://cdmshelp.veeva.com/gr/img/workbench/listings/dismiss-data-change.png)

FILTERING BY REVIEW STATUS:
  Hover over Review column header > "Review Filters" >
  select desired statuses > Click OK

![Review Status filter](https://cdmshelp.veeva.com/gr/img/workbench/listings/review-status-filter.png)

FILTERING BY QUERY STATUS:
  Hover over Review column header > "Query Filters" >
  select query statuses > Click OK

![Query Status filter](https://cdmshelp.veeva.com/gr/img/workbench/listings/review-query-status-filter.png)

FILTERING BY OBSERVATION STATUS:
  Hover over Review column header > "Observation Status Filters" >
  check desired statuses > Click OK

![Observation Status filter](https://cdmshelp.veeva.com/gr/img/workbench/review-obs-status-filter.png)

REFRESH:
  Production: automatic every 60 minutes or on new data packages
  Non-production: click "Refresh" button manually
  Low threshold: 30 seconds | High threshold: 90 seconds

CSV EXPORT: Listing menu > "Generate CSV"

![Generate CSV action](https://cdmshelp.veeva.com/gr/img/workbench/listings/generate-csv-action.png)

  Includes columns: Reviewed By, Reviewed On, Review Status,
  Review Reason, Review Change Flag (Y/N)

MODIFYING A REVIEW LISTING:

![Modify review listing](https://cdmshelp.veeva.com/gr/img/workbench/listings/modify-review-listing.png)

  Click "Modify" > confirm > make changes > "Validate and Save"

![Modification confirmation](https://cdmshelp.veeva.com/gr/img/workbench/listings/modify-review-listing-confirmation.png)

  WARNING: Modifying resets review status of ALL rows to "No Review"

REFRESH (Non-production): Click "Refresh" button in header

![Refresh review listing](https://cdmshelp.veeva.com/gr/img/workbench/refresh-review-listing.png)

WARNINGS:
  "Dynamic Results" warning: CQL uses functions like Today()
    - Review tracking may not be predictable
  "Non-Unique Rows" warning: Insufficient columns for unique identification
    - Review tracking may not be predictable
"""
},

"observations": {
    "title": "Managing Observations",
    "keywords": ["observation", "observations", "collaborate", "mismatch", "out of range", "unexpected", "assign observation", "pending"],
    "content": """
MANAGING OBSERVATIONS
=======================

Observations allow data managers to collaborate before generating formal
queries. They are visible wherever the Item is displayed across Core,
Review, and Custom listings.

REQUIRED PERMISSIONS:
  Create Observation - Create new observations
  View Observation   - View observations
  Close Observation  - Close observations
  Reply Observation  - Reply and set pending/open status

ACCESSING OBSERVATIONS:
  Via Navigation Drawer or Study menu after selecting a Study.

![Observations from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/observations-navigation-drawer.png)

![Observations from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/observations-from-study.png)

OBSERVATION STATUSES:
  Open    (blue triangle)  - Not yet addressed

![Open observation icon](https://cdmshelp.veeva.com/gr/img/workbench/blue-triangle-chart.png)

  Pending (orange triangle) - Has received a response

![Pending observation icon](https://cdmshelp.veeva.com/gr/img/workbench/orange-triangle-filled.png)

  Open & Pending (both icons) - Both statuses present

![Open and Pending combined](https://cdmshelp.veeva.com/gr/img/workbench/blue-orange-triangle.png)

  Closed  (no decoration)  - Requires no further action

DECORATIONS:
  Visual indicators appear at row and cell levels.

![Cell decorations](https://cdmshelp.veeva.com/gr/img/workbench/cell-decorations.png)

CREATING (Single):
  Step 1: Click a data cell to open the Cell Details panel
  Step 2: Click "Create Observation" in the Observations tab

![Observations tab](https://cdmshelp.veeva.com/gr/img/workbench/observations-tab.png)
  Step 3: Choose category: Mismatch, Out of Range, or Unexpected
  Step 4: Enter observation details
  Step 5: (Optional) Insert column data tokens via dropdown
  Step 6: Click Save

CREATING (Batch):
  Step 1: Click "Observations" button in upper-right navigation
  Step 2: Choose category from dropdown

![Category dropdown batch](https://cdmshelp.veeva.com/gr/img/workbench/observations-category-dropdown.png)

  Step 3: Click cells where observations are needed

![Multiple cells selected](https://cdmshelp.veeva.com/gr/img/workbench/observations-multiple-cells.png)

  Step 4: Click "Apply"
  Step 5: Enter observation details
  Step 6: Click "Submit"

![Submit batch observations](https://cdmshelp.veeva.com/gr/img/workbench/observations-submit-multiple-cells.png)

ASSIGNING:
  Step 1: Click observation row on Observations page
  Step 2: From Details panel: Click "Reply" > "Assign"
  Step 3: Select user from dropdown

![Assign observation](https://cdmshelp.veeva.com/gr/img/workbench/observations-assign-users.png)

  Step 4: Enter message
  Step 5: Click "Save"

RESPONDING:
  Click cell > "Reply" > set status (Open/Pending) > enter message > Save

CLOSING (Single): Click cell > "Close" > (optional message) > Save

![Close observation](https://cdmshelp.veeva.com/gr/img/workbench/observation-close-listing.png)

CLOSING (Batch): Click cells > "Close" > (optional message) > Save

EXPORTING:

![Generate CSV for observations](https://cdmshelp.veeva.com/gr/img/workbench/generate-csv-observations.png)

  Observations page > listing title > "Generate CSV" >
  refresh page > click Download CSV icon

LIMITATIONS:
  Cannot create, respond to, or close observations on locked Items/Event Dates.
"""
},

"protocol_deviations": {
    "title": "Protocol Deviations",
    "keywords": ["protocol deviation", "pd", "deviation", "inactivate", "severity", "category", "subcategory", "create pd"],
    "content": """
PROTOCOL DEVIATIONS
=====================

Protocol Deviations (PDs) track deviations from the study protocol. They can
be created manually or automatically via Checks/Rules.

PREREQUISITES:
  - Study designers must enable "Enable Protocol Deviations" in Studio
  - Categories, Subcategories, and Severities must be configured
  - Required permissions: View/Edit/Create Protocol Deviations

CREATION LEVELS:
  Subject-level: Create on Subject.Name
  Event-level:   Create on Event.Date
  Form-level:    Create on Form.Name
  Item-level:    Create on Item

CREATING (Single):
  Step 1: Click cell > Cell Details panel > Protocol Deviations tab
  Step 2: Click "Create PD"
  Step 3: Fill in:
          - Summary: Explanation of the deviation
          - Category: Select from dropdown
          - Date of Derivation: When derivation occurred
          - Severity: Select severity level
          - SubCategory: Select subcategory
          - Date Identified: When identified
          - Description: (optional) Additional details
  Step 4: Click "Submit"

CREATING (Bulk):
  Step 1: Click "PDs" button in listings
  Step 2: Click "Create"
  Step 3: Select rows via checkboxes
  Step 4: Click "Apply"
  Step 5: Complete the Protocol Deviation Action panel
  Step 6: Click "Submit"

INACTIVATING:
  Step 1: Navigate to the PD to inactivate
  Step 2: Click "Inactivate" in details
  Step 3: Select Change Reason (Updated information / Self-evident correction)
  Step 4: Click "Save"

VIEWING:
  - Cell Details panel (PD tab) - see PDs on individual data points

![PD in Cell Details panel](https://cdmshelp.veeva.com/gr/img/workbench/pd/cell-details-panel-pd.png)

  - Protocol Deviation Listings page - default listings per source

![PD from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/pd/study-menu.png)

![PD from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/pd/nav-drawer.png)

  - "All Protocol Deviations" listing aggregates all sources

EXPORTING:
  Open PD listing > "Generate CSV" > download from notification

![CSV notification](https://cdmshelp.veeva.com/gr/img/workbench/pd/csv-notification.png)

  OR: Protocol Deviations page > download icon

![Download icon](https://cdmshelp.veeva.com/gr/img/workbench/pd/download-icon.png)

EDC INTEGRATION:
  Workbench imports PDs from Veeva EDC automatically.
  Users can view but NOT edit EDC-created PDs. Inactivation is the only action.
"""
},

# ── DATA MANAGEMENT ──────────────────────────────────────────────────────────

"importing_edc_data": {
    "title": "Importing Veeva EDC Data",
    "keywords": ["import edc", "edc data", "edc import", "incremental", "automatic import",
                  "15 minutes", "design change", "core listing", "restricted data", "blinded",
                  "import paused", "reprocessing", "import summary", "import log", "issue log",
                  "package status", "queued", "skipped", "not imported"],
    "content": """
IMPORTING VEEVA EDC DATA
===========================

![Import Paused banner](https://cdmshelp.veeva.com/gr/img/workbench/import-paused.png)

REQUIRED PERMISSIONS:
  EDC Tools Tab        - Access EDC Tools configuration
  Manage Jobs          - Create, edit, delete scheduled jobs
  View Import          - Access the Import page
  Download Import Pkg  - Download import packages
  Restricted Data Access - View restricted/blinded data (if study has it)
  Default role: CDMS Lead Data Manager or Vault Owner security profile

HOW IT WORKS:
  EDC data imports into CDB automatically every 15 minutes (incremental).
  No user action is required - the import runs continuously.
  Study design changes load once daily at 00:00 GMT.
  During design change loads, ALL incremental refreshes pause until complete.
  "Import Paused" banner displays on the Import page during pause periods.

WHAT'S IMPORTED (INCREMENTAL PACKAGES):
  - Study properties
  - Site properties
  - Subject properties
  - All casebook data (every form item)
  - Queries (manual, system, external)
  - SDV (Source Data Verification) status
  - DMR (Data Management Review) status

CORE LISTINGS:
  CDB creates one Core Listing per form automatically.
  Default CQL:
    SELECT @HDR, * FROM source.filename
  Example:
    SELECT @HDR, * FROM EDC.Vital_Signs

  Default core listing columns include:
    - Study.Name, Site.Name, Site.PI
    - Event.Name, Event.Date, Event.Status
    - Subject.Name, Subject.Status
    - One column per form item

  Note: Administrators can configure custom core listing columns
  via the Configurations area.

IMPORT PAGE - PRIMARY SOURCE HEADER:

![Import page showing primary source information](https://cdmshelp.veeva.com/gr/img/workbench/import/import-page.png)

  - Import Summary       - Downloadable summary of all imports
  - Exported Date        - When EDC exported the data
  - Imported Date        - When CDB Workbench imported the data
  - Last Design Change   - Date/time of latest EDC protocol change
  - Form Record Count    - Number of records impacted by new package
  - Forms Impacted       - Number of affected forms

IMPORT SUMMARY DETAILS (per day):

![Import Summary table](https://cdmshelp.veeva.com/gr/img/workbench/import/import-summary.png)

  - Date
  - Number of incremental packages
  - Number of full packages
  - Error indicator (Yes/No)
  Filterable by: Import Date Range

ALL IMPORT PACKAGE STATUSES:
  Queued                          - Waiting for prior package to finish
  Paused                          - Manifest change detected; awaiting approval/rejection
  Approved                        - Manifest change approved; import proceeding
  Rejected                        - Manifest change was rejected
  Skipped                         - Superseded by a newer package (3PD only)
  In Progress                     - Import underway; no errors/warnings yet
  In Progress (with warnings)     - Import ongoing; warnings detected
  Error                           - Import FAILED due to errors
  Complete                        - Successfully imported; no issues
  Complete (with warnings)        - Successfully imported; warnings present
  Not Imported                    - Replaced by newer package before processing
  Reprocess in Progress           - Automatic reprocessing initiated
  Reprocessed Complete            - Reprocessing finished successfully
  Reprocessed Complete (w/warnings) - Reprocessing successful with warnings
  Reprocessed Error               - Reprocessing failed

DOWNLOADING AN IMPORT PACKAGE:
  Step 1. Navigate to Import for your study
  Step 2. Locate the source in the list
  Step 3. Click "Packages"
  Step 4. Find the package in the list
  Step 5. Click the Package link

![Click Package link to download](https://cdmshelp.veeva.com/gr/img/workbench/import/package-link.png)

  Step 6. Extract the downloaded ZIP folder

DOWNLOADING THE IMPORT LOG (CSV):

![Download Logs action](https://cdmshelp.veeva.com/gr/img/workbench/import/download-logs-action.png)

  Import > Packages > Package menu > "Download Logs"
  Log includes:
    - Transformation Start/Completion Time
    - Transformation Duration
    - Import Start/Completion Time
    - Import Duration

VIEWING THE ISSUE LOG:
  Packages page > Package menu > "View Package Details" > "Issues" tab
  Shows all import errors and warnings.
  Optional: Download as CSV for offline review.

RESTRICTED (BLINDED) DATA:
  Study designers can mark forms as restricted; all items in those
  forms become restricted.

  Users WITHOUT Restricted Data Access permission:
    - CQL projections exclude restricted item columns
    - CQL excludes derived columns referencing restricted items
    - SHOW/DESCRIBE commands do not return restricted items
    - Row-level restrictions hide entire form/item group rows
    - Restricted listing files include only default @HDR columns
    - Restricted sources: CQL returns no items/columns; all item,
      form, and item group definitions are marked restricted;
      all data rows are restricted; @HDR columns remain visible

AUTOMATIC REPROCESSING:
  CDB automatically retries PRODUCTION 3PD packages 24 hours after
  import (or last reprocess) if they contain ONLY these recoverable
  warning codes:
    D-002: Site not found
    D-003: Subject not found
    D-004: Event not found
  Exclusion: Non-production environments (TST, TRN, VAL) are NOT
  automatically reprocessed.

IMPORT PAUSE SCENARIOS:
  Imports pause automatically when:
    - A study design change is detected (daily 00:00 GMT load)
    - A load error occurs during processing
  The "Import Paused" banner appears on the Import page.
  Incremental imports resume once the design change completes.

NOTIFICATIONS:
  Email notifications are sent to:
    - The user who initiated the import
    - Users subscribed to the source (via Source Notifications)
  Reprocessing notifications are sent only if reprocessing results
  differ from the previous load.
"""
},

"importing_3pd": {
    "title": "Importing 3rd Party Data",
    "keywords": ["3rd party", "third party", "3pd", "manifest", "manifest.json", "csv import",
                  "ftp", "upload", "package loader", "zip", "source", "event matching",
                  "edc_matching", "codelist", "strict import", "blinded", "row_blinded",
                  "configuration change", "approval", "paused", "item group", "form sequence",
                  "row id", "group id", "distinct id", "date format", "data types"],
    "content": """
IMPORTING 3RD PARTY DATA - COMPLETE REFERENCE
================================================

REQUIRED PERMISSIONS:
  View Import          - Access the Import page
  API Access           - Access Vault EDC API and CDB
  Approve Import       - Approve/reject packages with config changes
  Download Import Pkg  - Download import packages
  Upload 3PD Packages  - Upload via CDB Package Loader
  Workbench Tab        - Access Data Workbench
  Default role: CDMS Lead Data Manager

PREREQUISITES:
  [ ] Study, Study Country, and Study Sites created in Veeva EDC
  [ ] Casebook Definition designed and published with schedule
  [ ] Casebook records exist for each Subject
  [ ] User has required permissions above

QUICK REFERENCE:
  1. Prepare CSV files (one per form, with Study/Site/Subject/Event columns)
  2. Create manifest.json (defines source, column mappings, data types)
  3. ZIP all files at the root level (no subfolders)
  4. Upload via Package Loader or FTP
  5. Monitor import status on Import > Packages page

CSV FILE STRUCTURE - REQUIRED COLUMNS:
  Study           - Study name from study__v record (manifest key: "study")
  Site            - Site number from Site record (manifest key: "site")
                    Note: Optional if Subject IDs are unique at Study level
  Subject         - Subject ID from Subject record Name field (manifest key: "subject")
  Event           - Visit; supports Name, External ID, Event Date, or auto-creation
                    (manifest key: "event")

CSV FILE STRUCTURE - OPTIONAL COLUMNS:
  Form            - Form name for multi-form CSVs (manifest key: "form")
  Form Sequence   - Required for repeating forms (manifest key: "formsequence")
  Item Group      - Item Group name for multi-group forms (manifest key: "itemgroup")
  Item Group Seq  - Required for repeating item groups (manifest key: "itemgroupsequence")
  Row External ID - External ID assignment (manifest key: "rowexternalid")
  Group ID        - Legacy field grouping records (manifest key: "groupid")
  Distinct ID     - Columns uniquely identifying records within a group
                    (manifest key: "distinctid")

MANIFEST EXAMPLES:

![Manifest example with multiple forms](https://cdmshelp.veeva.com/gr/img/workbench/manifest-example-multiple-forms.png)

![Manifest example with multiple item groups](https://cdmshelp.veeva.com/gr/img/workbench/manifest-example-multiple-item-groups.png)

![Example CSV items file](https://cdmshelp.veeva.com/gr/img/workbench/manifest-items-example-csv.png)

MANIFEST.JSON STRUCTURE:
  {
    "study": "YourStudyName",
    "source": "Labs",
    "data": [
      {
        "filename": "chemistry.csv",
        "study": "Study",
        "site": "Site",
        "subject": "Subject",
        "event": "Event",
        "items": {
          "Hemoglobin": {"type": "float", "precision": 1, "label": "HGB"},
          "WBC": {"type": "float", "precision": 2}
        }
      }
    ]
  }

SUPPORTED DATA TYPES & PROPERTIES:
  text      - Properties: length (default: 1500)
  integer   - Properties: min (default: -2,147,483,647), max (default: 2,147,483,647)
  float     - Properties: length, precision (default: 5), min, max
  date      - Properties: format (default: "yyyy-MM-dd")
  datetime  - Properties: format (default: "yyyy-MM-dd HH:mm")
  time      - Properties: format (default: "HH:mm")
  boolean   - Accepts: "true"/"false", "yes"/"no", "1"/"0"
  codelist  - Properties: codelist (references codelist by name)

ITEM CONFIGURATION - SIMPLE FORMAT:
  "items": {"Weight": "float"}

ITEM CONFIGURATION - ADVANCED FORMAT:
  "items": {
    "Weight": {
      "type": "float",
      "precision": 2,
      "name_override": "WEIGHT_KG",
      "label": "Weight (kg)"
    }
  }

  Note: name_override allows only alphanumeric, dashes, underscores (no whitespace)

SUPPORTED DATE/TIME FORMAT PATTERNS:
  Day-first:   dd-MM-yyyy, dd/MM/yyyy, dd.MM.yyyy, dd MMM yyyy, ddMMyyyy
  Month-first: MM/dd/yyyy, MM-dd-yyyy, MMM dd yyyy, MMddyyyy
  Year-first:  yyyy-MM-dd, yyyy/MM/dd, yyyy.MM.dd, yyyyMMdd
  2-digit year: dd-MM-yy, MM/dd/yy, yy-MM-dd
  With time:   yyyy-MM-dd HH:mm, dd/MM/yyyy HH:mm, MM/dd/yyyy HH:mm
  ISO 8601:    yyyy-MM-dd'T'HH:mm, yyyy-MM-dd'T'HH:mm:ss+HH:mm,
               yyyy-MM-dd'T'HH:mm:ssZ, yyyyMMdd'T'HH:mm:ssZ
  Time only:   HH:mm, HH:mm:ss
  Note: Surround 'T' with single quotes in manifest; omit in CSV data

EVENT MATCHING OPTIONS (edc_matching):
  Match on Name (default):
    "edc_matching": {"event": {"target": ["name"]}}
  Match on External ID:
    "edc_matching": {"event": {"target": ["external_id"]}}
  Set Default Event (package or file level):
    "edc_matching": {"event": {"default": "event_definition_name"}}
  Disable Matching (events outside EDC schedule):
    "edc_matching": {"event": false}

  Unmatched Events:
    generate: true (default)  - Creates new Event Definitions in
                                {source}_default_egd Event Group
    generate: false           - Fails import for unmatched events

  For repeating Event Groups, Workbench appends sequence numbers to
  External IDs for matching.

CODELIST CONFIGURATION (optional):
  "codelists": [
    {
      "name": "SEX",
      "external_id": "SEX",
      "codelist_data": [
        {"code": "M", "decode": "Male"},
        {"code": "F", "decode": "Female"}
      ]
    }
  ]
  Note: external_id is optional

FORM & ITEM GROUP MAPPING SCENARIOS:
  No Form, No Item Group   - Single form per CSV row
  Form defined, No IG      - Different form per row (form column)
  No Form, IG defined      - Grouped by Subject/Form; use itemgroupsequence
                             for repeating groups
  Form + IG both defined   - Rows grouped by Subject, form, and itemgroup
  Important: Repeating forms/item groups require explicit sequence columns
  to prevent cartesian products

STRICT IMPORT:
  "strict_import": true
  Restricts ingestion to manifest-defined items only.
  Can apply at package level or per-file. File-level overrides package-level.

DATA RESTRICTION (BLINDING):
  Item level:    "items": {"itemname": {"type": "text", "blinded": true}}
  Row level:     "row_blinded": "column_id"  (in data file object)
  File level:    {"filename": "file.csv", "blinded": true}
  Source level:  {"source": "Labs", "blinded": true}

  Blinded user behavior:
    - Restricted item columns excluded from CQL projections
    - Derived columns referencing restricted items excluded
    - Restricted rows fully excluded from result sets
    - Restricted CSV files show @HDR columns only
    - Restricted source hides all items/columns; only @HDR visible

ZIP PACKAGE STRUCTURE:

![Example ZIP file structure](https://cdmshelp.veeva.com/gr/img/workbench/example-zip-file.png)

  All files at root level (no folders inside the ZIP):
    - manifest.json
    - All CSV data files
  Naming convention: StudyName_Source_datetime.zip

UPLOAD METHODS:
  PACKAGE LOADER (Web UI):

![Package Loader in Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/import/package-loader.png)

![Drag-and-drop upload interface](https://cdmshelp.veeva.com/gr/img/workbench/import/cdb-package-loader-cloud.png)

    - Top bar > "Upload Data Packages" or drawer > "Package Loader"
    - Drag-and-drop or browse for ZIP file
    - Limit: 10 packages simultaneously, 200 MB max per file
    - Email notification sent upon completion

  FTP (File Transfer):

![FTP workbench directory](https://cdmshelp.veeva.com/gr/img/workbench/workbench-ftp-directory.png)

    - Protocol: FTP with explicit TLS (FTPS)
    - Port: 21 (default)
    - Host: {DNS}.veevavault.com
    - Username: {DNS}.veevavault.com+{USERNAME}
    - Password: Vault login password
    - Login Type: Normal
    - Transfer Type: Binary
    - Timeout: Increase to 180 seconds for large files
    - Upload to: "workbench" directory
    - After success: moved to "workbench/_processed/{study}/{source}"
    - After failure: moved to "workbench/_error" with timestamp

CONFIGURATION CHANGE DETECTION & APPROVAL:
  Triggers: Changes in manifest, file structure, or blinding config
  Workflow:
    1. System pauses import (status: "Paused")
    2. Queued packages wait for approval/rejection
    3. Approval/rejection skips intermediate packages (processes latest)
    4. First package from a new Source always auto-pauses for approval
  Requires: "Approve Import" permission (CDMS Super User or Lead DM)

  Package Detail Panel:

![View Package Details option](https://cdmshelp.veeva.com/gr/img/workbench/import/view-package-details.png)

    - Differences tab: Shows previous vs. current configuration changes
    - Associated Objects tab: Lists affected Export Definitions, Listings, Views

AFTER SUCCESSFUL IMPORT:
  - Definition records created with study/source relationships
  - Source field auto-populated from manifest
  - One Core Listing created per unique Form (CSV filename)
  - Default CQL: SELECT @HDR, * FROM source.filename
  - Form Definition: CSV filename without extension (e.g., "hematology")
  - Item Group Definition: "ig_" prefix + filename (e.g., "ig_hematology")
  - Listings visible after navigating away and returning to Core Listings

AFTER FAILED IMPORT:
  - ZIP moved to "workbench/_error" with timestamp appended
  - Error log: "<import datetime>_<package name>_errors.csv"
  - Error limit: 10,000 max entries before truncation
  - Download Issue Log: Packages > Package menu > View Package Details > Issues

IMPORT STATUSES:
  Queued                          - Waiting in queue
  Paused                          - Config change detected; awaiting approval
  Approved                        - Change approved; processing queued
  Rejected                        - Change rejected; reverts to last good load
  Skipped                         - Newer package processed first (3PD only)
  In Progress                     - Import underway
  In Progress (with warnings)     - Import ongoing; warnings found
  Error                           - Import FAILED
  Complete                        - Successfully imported
  Complete (with warnings)        - Imported with warnings
  Not Imported                    - Superseded by newer package
  Reprocess in Progress           - Auto-reprocessing started
  Reprocessed Complete            - Reprocessing succeeded
  Reprocessed Complete (w/warnings) - Reprocessing succeeded with warnings
  Reprocessed Error               - Reprocessing failed

AUTOMATIC REPROCESSING (Production only):
  Triggered 24 hours after import for recoverable warnings:
    D-002: Site not found
    D-003: Subject not found
    D-004: Event not found
  Not available in TST, TRN, or VAL environments.

IMPORTANT CONSTRAINTS:
  - Source name cannot be "EDC" (reserved for Veeva EDC)
  - Max 410 item columns per listing
  - Column names are CASE-SENSITIVE and must match manifest exactly
  - Only Hyphen Minus character supported (not Unicode Hyphen)
  - Don't use "Studyname", "Sitename", or "Subjectname" as headers
  - Study names with spaces: use actual name in manifest,
    replace spaces with underscores in CSV filenames
  - manifest.json filename is case-sensitive
  - UI shows most recent package plus last 30 days of packages
"""
},

"importing_reference_data": {
    "title": "Importing Reference Data",
    "keywords": ["reference data", "reference object", "reference import", "reference_manifest",
                  "non-clinical", "key relationship", "related_form", "related_item", "related_key",
                  "KEYMATCH", "ReferenceRelations", "SHOW Reference", "DESCRIBE Reference",
                  "related_item_function", "left outer join", "reference_object_name"],
    "content": """
IMPORTING REFERENCE DATA - COMPLETE REFERENCE
================================================

Reference objects are non-clinical datasets ingested into CDB alongside
clinical data. They function like Forms with contained Items but differ
in how they relate to header and form data. You must define relationships
to header and form data during ingestion (unlike Forms which have
predefined Study, Site, and Event relationships).

REQUIRED PERMISSIONS:
  View Import          - Access the Import page
  API Access           - Access Vault EDC API (required for CDB)
  Approve Import       - Approve/reject packages with config changes
  Download Import Pkg  - Download import packages
  Restricted Data Access - For studies with restricted data
  Default role: CDMS Lead Data Manager

PREREQUISITES:
  [ ] Study, Study Country, and Study Sites created in Veeva EDC
  [ ] Casebook Definition designed and published with complete schedule
  [ ] Casebook records exist for each Subject
  [ ] Clinical data from related forms must already exist in CDB
      OR be imported in the same upload package as the reference data

KEY RELATIONSHIP RULES:
  - Keys are Items in the reference object related to Items in Forms or Headers
  - Each reference object relates to a SINGLE Form or Header only
  - Key data types MUST match the related Item data types
  - Maximum 4 keys per reference object
  - Keys (or key combination) must be unique across the dataset
  - Reference objects cannot be repeating
  - Always joined as LEFT OUTER JOIN
  - Cannot use advanced joins with reference data
  - Reference objects lack attributes like Name or CreatedDate
    (cannot use @Form or @ItemGroup)
  - Can join with header data (@HDR) without explicit join in CQL
  - Must relate to at least one form in selection when used with forms

ITEM COLUMN LIMIT: Maximum 35 item columns per reference data import file

CSV FILE PREPARATION:
  - One column per data item
  - Column headers serve as Item Names
  - Filename (without extension) becomes the reference object name
  - Column headers CANNOT contain whitespace characters

MANIFEST FILE: "reference_manifest.json" (case-sensitive, exact filename)

MANIFEST JSON STRUCTURE:
  {
    "reference_data": [
      {
        "filename": "MedDRA.csv",
        "reference_object_name": "MedDRA_Query_List",
        "related": [
          {
            "related_form": "AE",
            "related_itemgroup": "ae_itemgroup",
            "related_item": "AETERM",
            "related_item_function": {
              "name": "CODEDCODE",
              "argument": ["LLTCD"]
            },
            "related_key": "AELLTCD"
          }
        ],
        "items": {
          "LIST_CODE": "text",
          "LIST_ID": "integer",
          "LIST_NAME": "text",
          "LLT_CODE": "integer",
          "LLT_NAME": "text",
          "LANG": "text",
          "AELLTCD": "integer"
        }
      }
    ]
  }

MANIFEST FIELD REFERENCE:
  reference_data[]
    filename              (Required) CSV filename containing reference data
    reference_object_name (Optional) Table name in CDB; defaults to filename
    related[]             (Required) Define key(s) or key combinations
      related_form_source (Optional) Source name for the related form
      related_form        (Required) Form name for data relation
                          Use "@HDR" to relate to header data
      related_itemgroup   (Required for forms) Item Group name
      related_item        (Required) Item name in the Form or Header
      related_key         (Required) Key column name in the reference data
      related_item_function (Optional) CQL function applied to related item
        name              CQL function name (e.g., "CODEDCODE")
        argument          Array of arguments for the function
    items{}               (Required) Column name to data type mapping
      {column_name}
        type              (Required) text, integer, date, or datetime
        length            (Optional, text) Text character limit
        min               (Optional, integer) Minimum value
        max               (Optional, integer) Maximum value
        format            (Optional, date/datetime) Date format pattern

SUPPORTED DATA TYPES: text, integer, date, datetime

SUPPORTED DATE FORMATS:
  Day-first:   dd-MM-yyyy, dd/MM/yyyy, dd.MM.yyyy, dd MMM yyyy,
               dd-MMM-yyyy, dd/MMM/yy, ddMMMyyyy, ddMMyyyy
  Month-first: MM/dd/yyyy, MM/dd/yy, MMM dd yyyy, MMM/dd/yyyy,
               MMddyyyy, MMMddyyyy
  Year-first:  yyyy-MM-dd, yyyy/MM/dd, yyyy.MM.dd, yyyyMMdd,
               yyyy MM dd, yyyy.dd.MM
  2-digit year: dd-MM-yy, dd.MM.yy, yy-MM-dd, yy/MM/dd
  DateTime:    dd/MM/yyyy HH:mm, MM/dd/yyyy HH:mm,
               yyyy-MM-dd'T'HH:mm:ss+HH:mm,
               yyyy-MM-dd'T'HH:mm:ssZ, yyyyMMdd'T'HH:mm:ssZ

ZIP PACKAGE STRUCTURE:
  All files at root level (no folders inside the ZIP):
    - reference_manifest.json
    - All reference data CSV files
  Multiple reference_data entries supported for different tables
  To relate to Header (@HDR): use "@HDR" for related_form and
  the header property name for related_item

IMPORT METHODS:
  FTP: Upload ZIP to "workbench" directory; CDB imports automatically
  Package Loader: Upload via Workbench UI (top bar or Navigation Drawer)

AFTER SUCCESSFUL IMPORT:
  - CDB creates all reference object records
  - Source field auto-populated from manifest value
  - ZIP moved to "workbench/_processed/{study}/{source}"
  - FTP imports: date/time appended to filename
  - Package Loader: file moved to Vault File Staging location

IMPORT STATUS NOTE:
  For a package to reach "Complete" status, a Workbench user must
  open a listing. Otherwise, it stays "In Progress".
  Exception: Studies with auto swap enabled (default for incremental
  and OpenEDC studies) don't require this.

IMPORT STATUSES:
  In Progress                     - Import underway
  In Progress (with warnings)     - Import ongoing; warnings found
  Error                           - Import FAILED
  Complete                        - Successfully imported
  Complete (with warnings)        - Imported with warnings
  Reprocess in Progress           - Auto-reprocessing started
  Reprocessed Complete            - Reprocessing succeeded
  Reprocessed Complete (w/warnings) - Reprocessing with warnings
  Reprocessed Error               - Reprocessing failed
  Orange highlighting indicates warnings present.

AUTOMATIC REPROCESSING (Production only):
  Triggered 24 hours after import for recoverable warnings:
    D-002: Site not found
    D-003: Subject not found
    D-004: Event not found
  Not available in TST, TRN, or VAL environments.

DOWNLOADING IMPORT PACKAGES:
  Step 1. Navigate to Import for your study
  Step 2. Locate source in the list
  Step 3. Click "Packages"
  Step 4. Find the package
  Step 5. Click the Package link to download ZIP

![Click Package link to download](https://cdmshelp.veeva.com/gr/img/workbench/import/package-link.png)

  Step 6. Extract and review files

DOWNLOADING IMPORT/ISSUE LOGS:

![Download Logs action](https://cdmshelp.veeva.com/gr/img/workbench/import/download-logs-action.png)

  Packages > Package menu > "Download Logs"
  Import Log includes: Transformation Start/Completion/Duration,
                       Import Start/Completion/Duration
  Issue Log: Packages > Package menu > "View Package Details" > Issues tab
  Optional: Download issue log as CSV

QUERYING REFERENCE DATA IN CQL:
  SELECT * FROM Reference_Object_Name
    - Select all items from a reference object
  SHOW Reference
    - List all reference objects in the study
  DESCRIBE Reference <Reference_Object_Name>
    - Show all items defined on a reference object
  ReferenceRelations <Reference_Object_Name>
    - Returns: reference_object_name, related_form,
               related_item, related_key
  KEYMATCH(form_name, reference_object)
    - Returns true if match exists between related_item
      and related_key; false otherwise

CQL FUNCTIONS SUPPORTED FOR REFERENCE DATA:
  Text functions:
    CONCAT, LENGTH, TRIM, LTRIM, RTRIM, UPPER, LOWER, LEFT, RIGHT
  Date functions:
    ADDDATE, SUBDATE, DATEDIFF, DATE_FORMAT, SITENORMALIZEDDATE,
    RAWDATE, SDTMDATEFORMAT, STR_TO_DATE, CURDATE, NOW,
    YEAR, MONTH, WEEK, DAY, HOUR, MINUTE, SECOND, LAST_DAY

CQL FUNCTIONS NOT AVAILABLE FOR REFERENCE DATA:
  FROZEN, ILB, LABEL, LASTCODED, LASTMODIFIEDDATE,
  LOCKED, SIGNED, STATUS

KEY CONSTRAINTS SUMMARY:
  - Max 35 item columns per import file
  - Max 4 keys per reference object
  - Keys must be unique or unique in combination
  - Reference objects cannot be repeating
  - Data type matching required between keys and related items
  - Single Form or Header relationship per reference object
  - Left outer join always used (no advanced joins)
  - Column headers cannot contain whitespace
  - reference_manifest.json filename is case-sensitive
"""
},

"import_package_config": {
    "title": "Import Package Configuration (Manifest Builder)",
    "keywords": ["manifest builder", "package configuration", "configure manifest", "manifest tool", "wizard", "codelists"],
    "content": """
IMPORT PACKAGE CONFIGURATION (MANIFEST BUILDER)
==================================================

The CDB Manifest Builder is a step-by-step wizard for creating manifest files
without writing JSON. Available at:
  General Release:  https://cdb-1-wkb-ipb.vaultcdb.com/manifest/
  Limited Release:  https://cdb-1002-wkb-ipb.vaultcdb.com/manifest/

No Vault login required to access.

STEP 1: PACKAGE CONFIGURATION

![Next button to advance through steps](https://cdmshelp.veeva.com/gr/img/workbench/builder/next.png)

  - Study Name (must exactly match CDB study name)
  - Source name (unique identifier for this data source)
  - Primary Source checkbox (for OpenEDC studies only)
  - Strict Import (restricts import to defined columns only)
  - Study matching: Name or External ID
  - Site matching: Name or Number
  - Event matching: Name/External ID, with optional default

STEP 2: ADD DATA FILES

![Add new data file interface](https://cdmshelp.veeva.com/gr/img/workbench/builder/add-new-data-file.png)

  - Upload existing CSV files or create new templates
  - Drag-and-drop or browse
  - CDB reads header rows automatically
  - Only Hyphen Minus character supported (not Unicode Hyphen)

STEP 3: FILE CONFIGURATION
  3.1 COLUMN MAPPING: Map Study, Site, Subject, Event columns
      - Optional: Form Label, Form column, Form Sequence
      - WARNING: Avoid column headers "Studyname", "Sitename", "Subjectname"

  3.2 ITEM MAPPING: Configure data items

![Column mapping interface](https://cdmshelp.veeva.com/gr/img/workbench/builder/new-column-mapping.png)

      - Item Column (header), Item Label, Data Type
      - Properties: Length, Min, Max, Precision, Format, Codelist
      - Blinding options available

  3.3 REORDER COLUMNS: Drag-and-drop or use position buttons

![Drag-and-drop reorder columns animation](https://cdmshelp.veeva.com/gr/img/workbench/builder/reorder-columns.gif)

  3.4 UNIQUE IDENTIFIERS: For repeating Forms/Item Groups
      - Select Group Identifier and Distinct Identifier per column

STEP 4: SUMMARY & GENERATION
  - Review all configuration
  - Edit settings via menu options
  - Generate manifest (produces ZIP with manifest.json + CSV templates)

![Generate Manifest button](https://cdmshelp.veeva.com/gr/img/workbench/builder/generate-manifest-button.png)

CODELISTS CONFIGURATION:

![New Codelist button](https://cdmshelp.veeva.com/gr/img/workbench/builder/new-codelist-button.png)

![New Codelist dialog](https://cdmshelp.veeva.com/gr/img/workbench/builder/new-codelist-dialog.png)

![Add Codelist Item button](https://cdmshelp.veeva.com/gr/img/workbench/builder/add-codelist-item-button.png)

![Codelist item configuration](https://cdmshelp.veeva.com/gr/img/workbench/builder/codelist-item-config.png)

![Edit Codelist option](https://cdmshelp.veeva.com/gr/img/workbench/builder/edit-codelist.png)

![Delete Codelist option](https://cdmshelp.veeva.com/gr/img/workbench/builder/delete-codelist.png)

![Delete Codelist confirmation dialog](https://cdmshelp.veeva.com/gr/img/workbench/builder/delete-codelist-confirmation.png)

  Click "+ New Codelist" > enter Name, optional External ID
  Add Code-Decode pairs > reference in item configuration
  Edit/Delete via Actions menu

NOTE: Configuration is only saved via ZIP package generation.
  After generating, populate CSV data, compress to ZIP, and import.
"""
},

"key_mapping": {
    "title": "Mapping Keys for Import",
    "keywords": ["key mapping", "map", "mapping", "incoming value", "site mapping", "subject mapping", "event mapping", "manage key mappings"],
    "content": """
MAPPING KEYS FOR IMPORT
=========================

Map incoming 3PD values to existing EDC values without changing source data.
This eliminates the need for costly vendor data modifications.

REQUIRED PERMISSIONS:
  Permission               Purpose
  ──────────────────────────────────────────────────────────
  View Import              Access the Import page
  Manage Key Mappings      Create and manage key mapping configurations
  Workbench Tab            Access Data Workbench
  Restricted Data Access   Required if study contains restricted data
  Default role: CDMS Super User

ACCESSING KEY MAPPING:
  Method 1: Navigation Drawer > Import > Key Mappings
  Method 2: Studies page > Study menu > Import > Key Mappings

![Import from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/import/key-mappings/import-nav-drawer.png)

![Import from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/import/key-mappings/import-study-menu.png)

KEY MAPPING PAGE COLUMNS:
  Key Mapping Type      | Hierarchy level (Study/Site/Subject/Event)
  Last Successful Upload | Date/time (UTC) of last successful upload
  Uploaded By           | Username who uploaded
  Status                | Pending, Complete, or Error

4 MAPPING TYPES (hierarchical):

  1. STUDY MAPPING:
     Required columns: Mapping Type, Study, Incoming Value
     Mapping Type: "name" (matches Study Name) or "external_id" (matches External ID)
     Example:
       Mapping Type | Study     | Incoming Value
       name         | Cholecap  | Cholecap_Protocol1

  2. SITE MAPPING:
     Required columns: Mapping Type, Site, Incoming Value
     Mapping Type: "name" (matches site name) or "number" (matches site number)
     Example:
       Mapping Type | Site                               | Incoming Value
       name         | Pleasanton General Hospital West   | PGH-W

  3. SUBJECT MAPPING:
     Required columns: Subject, Incoming Value
     Example:
       Subject     | Incoming Value
       0101-10001  | 101-10001

  4. EVENT MAPPING:
     Required columns: Mapping Type, Event, Event Sequence, Incoming Value
     Mapping Type: "name" or "external_id"
     Event Sequence must be a positive integer
     Example:
       Mapping Type | Event   | Event Sequence | Incoming Value
       name         | Visit_1 | 1              | Visit_1

HOW TO CREATE A KEY MAPPING:
  Step 1: Navigate to Import > Key Mapping
  Step 2: Click "Key Map Template" > select mapping type
  Step 3: Download the template CSV (includes study reference data)
  Step 4: Fill in the CSV following the format above
  Step 5: Click "Import Mapping" button
  Step 6: Select Key Type from dropdown
  Step 7: Drag and drop CSV file into upload area
  Step 8: Click "Import"
  Step 9: Monitor status: Pending -> Complete or Error

![Import Mapping button](https://cdmshelp.veeva.com/gr/img/workbench/import/key-mappings/import-mapping-button.png)

TEMPLATE CONTENTS:
  Study template: CSV with Study Name and External ID
  Site template: CSV with Site Number and Site Name for all sites
  Subject template: CSV with all Subject IDs
  Event template: CSVs with Event Definitions and Event Group Definitions

COMMON ERRORS & RESOLUTIONS:
  Error                    | Resolution
  ──────────────────────────────────────────────────────────
  Missing column headers   | Ensure exact header names as specified above
  Extra columns present    | Remove non-required columns
  Invalid Mapping Type     | Use only "name" or "external_id" (or "number" for sites)
  Mixed Mapping Types      | Use one mapping type per file only
  No records               | Add data rows below headers
  Duplicate Incoming Values| Remove duplicates; each must be unique
  Invalid Event Sequence   | Use positive integers only

IMPORTANT NOTES:
  - Mappings apply to FUTURE imports only (not already imported data)
  - To apply new mappings: wait for reprocess or import new package
  - One mapping type per file (no mixing name and external_id)
  - Each source-level combination supports up to 4 distinct key mappings
  - New uploads replace existing mappings for the same source/level pairing

MANAGING EXISTING MAPPINGS:
  Download: Mapping menu (three dots) > "Download Mapping"
  Delete: Mapping menu > "Delete Mapping" > confirm
  WARNING: Deleting prevents future packages from using those keys
"""
},

"audit_log": {
    "title": "Import Audit Log",
    "keywords": ["audit log", "import audit", "packages log", "approvals log", "audit trail", "import history"],
    "content": """
IMPORT AUDIT LOG
==================

CDB records audit events for package imports, reprocessing, and
approval/rejection decisions on the Import > Audit Log page.

REQUIRED PERMISSIONS:
  Workbench Tab, View Import
  Default roles: CDMS Data Manager, CDMS Lead Data Manager, CDMS Super User
  Restricted Data Access required if study contains restricted data

ACCESSING THE AUDIT LOG:

  Method 1 - Via Navigation Drawer:
    Step 1: Open Navigation Drawer > Import
    Step 2: Select "Audit Log"

![Import from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/import/audit-log/import-nav-drawer.png)

  Method 2 - Via Study Menu:
    Step 1: Studies page > select study > Study menu
    Step 2: Navigate to Import > "Audit Log"

![Import from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/import/audit-log/import-study-menu.png)

  Method 3 - Via Source Link:
    Click the "Audit Log" link for a specific source on the Source listing

![Source-specific Audit Log link](https://cdmshelp.veeva.com/gr/img/workbench/source-audit-log-link.png)

TWO LOG TYPES (select from dropdown):

![Log Types dropdown](https://cdmshelp.veeva.com/gr/img/workbench/import/audit-log/log-types.png)

  PACKAGES LOG - Records import of packages into Workbench
  Columns: Study, Source, Package, Uploaded Date, Uploaded By,
           Transform Start/Completion (UTC), Loading Start/Completion (UTC),
           Loaded By, Imported Date, Status

  IMPORT APPROVALS LOG - Tracks approval/rejection decisions
  Columns: Study, Source, Package, Uploaded Date, Uploaded By,
           Decision (Approved/Rejected), Decision By, Decision Date, Reason

FILTERING THE AUDIT LOG:
  Step 1: Navigate to Import > Audit Log
  Step 2: Select a Source from the dropdown (default: All)
  Step 3: Select or enter a Start Date

![Start Date selection](https://cdmshelp.veeva.com/gr/img/workbench/import/audit-log/start-date.png)

  Step 4: Select or enter an End Date

![End Date selection](https://cdmshelp.veeva.com/gr/img/workbench/import/audit-log/end-date.png)

  Step 5: Click "Apply"
  NOTE: Maximum 90-day date range. Default sort: Import Date descending.

DOWNLOADING THE AUDIT LOG:
  Step 1: Navigate to Import > Audit Log
  Step 2: Click the "Download" button

![Download button](https://cdmshelp.veeva.com/gr/img/workbench/import/audit-log/download-button.png)

  Step 3: Save CSV file: "{Study_Name}-Ingestion_Audit_Trail-{DateTime}.csv"
  Step 4: Open in preferred CSV viewer
"""
},

"import_errors": {
    "title": "Data Import Errors & Warnings Reference",
    "keywords": ["error", "warning", "import error", "troubleshoot", "fix import", "resolve error", "issue log", "error code"],
    "content": """
DATA IMPORT ERRORS & WARNINGS
================================

Type any error code (P-001, F-001, D-003, etc.) into this assistant
for specific resolution steps!

Import logs capture up to 10,000 errors and warnings per package.

ERRORS (must fix before import succeeds):
  G-001: Package could not be imported -> fix all other errors
  L-001: Could not load (internal) -> retry import
  L-002: Could not load -> contact Veeva Support
  P-001: Manifest unreadable -> fix JSON syntax
  P-002: Study not found -> verify study name (case-sensitive)
  P-003: No source value -> add "source" to manifest
  P-004: No access -> request study access
  P-005: Missing study object -> add "study" to manifest
  P-006: No valid files -> check CSV filenames match manifest
  P-030: Primary source on EDC study -> only External studies use primary
  F-001: File not found -> add CSV or fix filename
  F-002: Extra file in ZIP -> remove or add to manifest
  F-003: Missing column mapping -> add study/site/subject/event
  F-004/005: Duplicate columns -> rename to unique
  D-001: Study mismatch -> fix study value in CSV
  D-006: Row structure mismatch -> check manifest structure
  D-007: Config issue -> check manifest configuration
  D-024: Uniqueness violation -> ensure unique keys
  D-029/030: Duplicate rows -> add distinguishing keys
  D-037: File conflict -> combine files referencing same form

WARNINGS (import continues, data may be skipped):
  D-002: Site not found -> verify site number (auto-reprocesses)
  D-003: Subject not found -> verify subject ID (auto-reprocesses)
  D-004: Event not found -> verify event name (auto-reprocesses)
  D-010: Unknown field config -> field ignored
  D-011: Invalid numeric value -> value ignored
  D-012: Value doesn't match format -> value ignored
  D-015: Duplicate row -> row ignored
  D-017: Text too long -> value ignored
  D-019: Value exceeds constraints -> value ignored
  D-020: Invalid value for type -> value ignored
  D-021: Type interpretation failure -> check data types
  D-022/023: Configuration error -> check manifest items
  D-035: Boolean validation failure -> use true/false, yes/no, or 1/0

REFERENCE DATA ERRORS (R-Series):
  R-001/002/003: Missing related properties -> check manifest
  R-005: Data type mismatch -> fix related key types
  R-008: Too many items -> max 35 items per reference object
  R-009: Unsupported data type -> float, time, boolean not supported

TROUBLESHOOTING STEPS:
  1. Import > Packages > Package menu > "Download Logs"
  2. Open Issue Log CSV
  3. Find error codes in the log
  4. Type the error code into this assistant for specific fix steps
  5. Fix data/manifest, re-ZIP, re-upload
"""
},

# ── EXPORT & DEPLOYMENT ──────────────────────────────────────────────────────

"exports": {
    "title": "Exporting Data",
    "keywords": ["export", "export definition", "generate package", "csv export", "sas export",
                  "schedule export", "raw export", "ftp delivery", "export package", "system listings",
                  "manifest", "sync with parent", "impacted", "short title", "blinded export",
                  "review listing export", "codelist decode", "raw date", "unit translation",
                  "Sys_Sites", "Sys_Subjects", "Sys_Events", "Sys_Forms", "Sys_ILB", "Sys_Links",
                  "Sys_PD", "duplicate column", "coding columns", "local labs", "FTP connection"],
    "content": """
EXPORTING DATA - COMPLETE REFERENCE
======================================

REQUIRED PERMISSIONS:
  View Casebook               - View study data
  View Export                  - Access export area
  Create Export Definition     - Create new definitions
  Generate Export Package      - Generate CSV/SAS packages
  Delete Export Definition     - Delete definitions
  View Export Packages         - View generated packages
  Restricted Data Access       - Required for blinded data exports
  Default roles: CDMS Lead Data Manager, CDMS Data Manager

ACCESS: Navigation Drawer > Export area, or Study menu > Export

![Export in Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/export/navigation-drawer-export.png)

![Export in Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/export/study-menu.png)

EXPORT TYPES:
  Custom (None):
    - Includes only your selected listings/data
    - No standardized conventions
    - System Listings are optional

  Raw:
    - Includes ALL core listing exports (even with no data)
    - Dates display in both default and RawDate() format
    - Unit items include translated columns
    - Codelist items include _DECODE columns
    - Includes System Listings by default:
        Sys_Sites    - Study, Site, PI information
        Sys_Subjects - Subject status/ID
        Sys_Events   - Event metadata (Window Status, Frozen/Locked/Signed)
        Sys_Forms    - Form submission, SDV, DMR, signature tracking
        Sys_ILB      - Inspection Lock Box data
        Sys_Links    - Form links
        Sys_PD       - Protocol Deviations

  Raw Export Auto-Generated Form Columns:
    Study.Name, Site.Number, Subject.Name, EventGroup.Name,
    EventGroup.SeqNbr, Event.Name, Event.Date, Event.VisitMethod,
    Event.Status, Form.Name, Form.DataSource, Form.SeqNbr,
    Form.LastModifiedDate, ItemGroup.SeqNbr

CREATING AN EXPORT DEFINITION:

![Create button for new Export Definition](https://cdmshelp.veeva.com/gr/img/workbench/export/create-button.png)

  Step 1. Navigate to Export > Definitions
  Step 2. Click "+ Create"
  Step 3. Enter Title (displays in Name column)
  Step 4. Select Type: Raw or None (Custom)
  Step 5. Add optional Description
  Step 6. Click Next
  Step 7. Drag/drop listings from Available to Selected Listings

![Drag-and-drop listings to export](https://cdmshelp.veeva.com/gr/img/workbench/export/add-listings-to-export.gif)

  Step 8. Click Next
  Step 9. Enter optional Short Title (becomes the export filename)
  Step 10. Edit listing Title if needed
  Step 11. Click Save

  Note: Adding a listing creates a COPY as an Export Listing.
  Actions apply only to the export copy, not the original.

EXPORT DEFINITION WORKFLOW:

![Draft status badge](https://cdmshelp.veeva.com/gr/img/workbench/export/export-draft-status.png)

  Status Progression: Draft -> Published (when all listings marked Ready)
  Returns to Draft if any listing is invalidated.
  Can generate packages in either state.

  Marking Listings Ready:
    1. Open Export Definition
    2. Verify listing readiness
    3. Click "Ready" in Status Toggle

![Ready status toggle](https://cdmshelp.veeva.com/gr/img/workbench/export/export-listing-ready.png)

GENERATING & DOWNLOADING PACKAGES:
  Step 1. Export > Definitions > find your definition
  Step 2. Export menu > "Generate Package"

![Generate Package menu option](https://cdmshelp.veeva.com/gr/img/workbench/export/generate-package.png)

  Step 3. Choose format: CSV or SAS (sas7bdat)
  Step 4. Wait for completion > click Download (ZIP file)

![Download export package](https://cdmshelp.veeva.com/gr/img/workbench/export/download-package.png)

  Package Contents:
    - One file per export listing (CSV or sas7bdat)
    - manifest.json describing package contents
    - All files encoded in UTF-8

  Package Availability: 30 days from generation (restarts if modified)
  Tip: Set encoding to UTF-8 when opening in Excel.

SCHEDULING RECURRING EXPORTS:
  Limit: Up to 5 schedules per definition. No duplicate schedules allowed.

  Step 1. Open Export Definition
  Step 2. Definition menu > "Properties"
  Step 3. Click "Edit"
  Step 4. Click "Add Schedule"
  Step 5. Check "Schedule" checkbox
  Step 6. Set Date and Time (UTC) for first export
  Step 7. Select Interval: Daily, Weekly, or Monthly
  Step 8. Select Format: CSV or SAS
  Step 9. (Optional) Check "Delivery" and select FTP destination
  Step 10. Click Save

  Interval behavior: Next package generates after interval passes
  from the initial date. Example: Weekly from Dec 7 12:00 AM UTC
  generates next on Dec 14 12:00 AM UTC.

  To stop: Edit Properties > clear "Schedule" checkbox > Save

CHANGE DETECTION & SYNCHRONIZATION:
  Detected Changes:
    - CQL statement updates for Custom Listings
    - CQL updates for View Listings (if directly included)
    - Study design changes applied to Core Listings (Raw type only)
    - Parent listing CQL updates affecting child listings

  NOT Detected:
    - Comments, line breaks, tabs, whitespace changes
    - Listing Name or property updates
    - Design changes to None-type exports using SELECT *

  Detection Triggers: Swap (new data), saved CQL changes, deployment events

![Changes detected indicator](https://cdmshelp.veeva.com/gr/img/workbench/export/changes-detected.png)

  Sync Process:
    Step 1. Navigate Export > Definitions
    Step 2. Click "Impacted" filter

![Impacted listings filter](https://cdmshelp.veeva.com/gr/img/workbench/export/impacted-filter.png)
    Step 3. Open affected Definition
    Step 4. Click "Impacted" on listings
    Step 5. Click "Compare" for target listing

![Compare changes button](https://cdmshelp.veeva.com/gr/img/workbench/export/compare-button.png)

    Step 6. Review Change Comparison panel

![Change Comparison panel](https://cdmshelp.veeva.com/gr/img/workbench/export/change-comparison-panel.png)

    Step 7. Click "Sync with Parent"

![Sync with Parent button](https://cdmshelp.veeva.com/gr/img/workbench/export/sync-with-parent-button.png)
    Step 8. Confirm in dialog

  Bulk Sync: Select checkboxes (or "Select All") > "Sync with Parent"
  Requirement: Must be Export Definition owner or Vault Owner

EDITING EXPORT DEFINITIONS:
  Renaming Listings:

![Edit button](https://cdmshelp.veeva.com/gr/img/workbench/export/edit-button.png)

![Rename listing title field](https://cdmshelp.veeva.com/gr/img/workbench/export/rename-listing.png)

![View button to exit edit mode](https://cdmshelp.veeva.com/gr/img/workbench/export/view-button.png)

    Open Definition > Click "Edit" > Enter new name > Click "View"

  Modifying Included Listings:

![Select Listings action](https://cdmshelp.veeva.com/gr/img/workbench/export/modify-listings-action.png)

![Remove listing button](https://cdmshelp.veeva.com/gr/img/workbench/export/remove-listing.png)

    Actions menu > "Select Listings" > Drag/drop to add/remove > Save

  Editing Properties:

![Properties menu option](https://cdmshelp.veeva.com/gr/img/workbench/export/export-definition-menu-properties.png)

![Properties dialog - view mode](https://cdmshelp.veeva.com/gr/img/workbench/export/properties-dialog-view.png)

![Properties dialog - edit mode](https://cdmshelp.veeva.com/gr/img/workbench/export/properties-dialog-edit.png)

    Definition menu > "Properties" > "Edit" > Modify > "Save"
    Constraint: Only creators and Vault Owners can edit

  Copying Definitions:

![Save As action](https://cdmshelp.veeva.com/gr/img/workbench/export/save-as-action.png)

    Definition menu > "Save As" > Enter new Title > Save

  Deleting Definitions:
    Export menu > "Delete" (only creators can delete)

RESTRICTED (BLINDED) DATA IN EXPORTS:
  - Unblinded checkbox selected: Only Restricted Data Access holders
    can download packages with restricted data
  - Source-level restriction: Blinded packages exclude entire source;
    listing excluded if source-only
  - Form-level restriction: Blinded packages exclude Form data;
    removes @HDR, @Form, @ItemGroup info; listing excluded if Form-only
  - Item-level restriction: Blinded packages exclude Item columns;
    derived columns also excluded if dependent on restricted Item
  - Manifest file indicates blinded attribute for each blinded item

REVIEW LISTING COLUMNS IN EXPORTS:
  Appended after regular listing columns:
    - Reviewed By
    - Reviewed On
    - Review Status
    - Review Reason
  Note: Review Change Flag column may not display if blinding or
  masking settings mismatch between Review Listing and export definition

RAW EXPORT - DATE/DATETIME FORMATS:
  Recording        | Raw Format
  27-Oct-2020      | 27-Oct-2020
  ?-Oct-2020       | UN-Oct-2020
  ?-?-2020         | UN-UNK-2020
  27-Oct-2020 10:40| 27-Oct-2020 10:40
  27-Oct-2020 ?    | 27-Oct-2020 UN:UN
  ?-Oct-2020 ?     | UN-Oct-2020 UN:UN
  ?-?-2020 ?       | UN-UNK-2020 UN:UN

RAW EXPORT - UNIT TYPE ITEMS:
  Example "Weight" collected in kilograms generates:
    Weight, Weight_UOM, Weight_TRANSLATED, Weight_UOM_TRANSLATED

![Decode column example in raw export](https://cdmshelp.veeva.com/gr/img/workbench/export/decode-example.png)

RAW EXPORT - CODELIST DECODES:
  Decoded values in columns named with "_DECODE" suffix.
  On duplicate headers, appends numbers (2, 3, 4).
  Example: "signed_consent_form_DECODE_2"

RAW EXPORT - DUPLICATE COLUMN HANDLING:
  System-generated columns (_RAW, _UOM) auto-append "_2"
  User-defined duplicates: CDB prepends ItemGroup Name during generation

RAW EXPORT - CODING COLUMNS (WHODrug):
  CodingStatus, DictionaryRelease, DrugCD, DrugName,
  PreferredCD, PreferredName, ATC4CD, ATC4, ATC3CD, ATC3,
  ATC2CD, ATC2, ATC1CD, ATC1, LastCodedBy, LastCodedDate

RAW EXPORT - CODING COLUMNS (MedDRA):
  CodingStatus, DictionaryRelease, LLTCD, LLT, PTCD, PT,
  HLTCD, HLT, HLGTCD, HLGT, SOCCD, SOC, PrimaryPath,
  LastCodedBy, LastCodedDate

RAW EXPORT - LOCAL LABS COLUMNS:
  LBDTC (Collection Datetime), LBDTC_RAW, LBAGE (Lab Age),
  LBAGE_UOM, LBAGE_TRANSLATED, LBAGE_UOM_TRANSLATED,
  LBTEST, LABMODIFIER, LBORRES (Lab Result),
  DECODE_LBORRES, TRANSLATED_LBORRES, UOMTRANSLATED_LBORRES,
  LBORNRLO (Normal Range Lower), UOM_LBORNRLO,
  TRANSLATED_LBORNRLO, UOMTRANSLATED_LBORNRLO,
  LBORNRHI (Normal Range Upper), UOM_LBORNRHI,
  TRANSLATED_LBORNRHI, UOMTRANSLATED_LBORNRHI,
  LBOVRDNRLO (Override Lower), UOM_LBOVRDNRLO,
  TRANSLATED_LBOVRDNRLO, UOMTRANSLATED_LBOVRDNRLO,
  LBOVRDNRHI (Override Upper), UOM_LBOVRDNRHI,
  TRANSLATED_LBOVRDNRHI, UOMTRANSLATED_LBOVRDNRHI,
  LBSTNRC, DECODE_LBSTNRC, LBOVRDNRC, DECODE_LBOVRDNRC,
  LBNRIND, LBCLSIG

FTP CONNECTION SETUP (EDC Tools):

![New FTP Connection form for CDB](https://cdmshelp.veeva.com/gr/img/edc-tools/ftps/new-ftp-connection-cdb.png)

  Step 1. Navigate Tools > EDC Tools > FTPs
  Step 2. Click "+ New FTP"
  Step 3. Enter FTP Name (displays in Export Delivery dropdown)
  Step 4. Select Type: CDB
  Step 5. Enter User Name (format: "domain.veevavault.com+username@domain.com")
  Step 6. Enter Password and Confirm Password
  Step 7. Select FTP Scheme (FTPS for Vault FTP)
  Step 8. Enter Host (format: "{DNS}.veevavault.com")
  Step 9. Enter Port
  Step 10. Enter Destination Path (create path in FTP first)
  Step 11. Click Save
  Requires: Vault Owner security profile

FTP CONNECTION SETUP (System Tools):

![System Tools FTP Connections](https://cdmshelp.veeva.com/gr/img/edc-tools/ftps/system-tools-ftp-connection.png)

![System Tools New FTP button](https://cdmshelp.veeva.com/gr/img/edc-tools/ftps/system-tools-new-ftp.png)

  Tools > System Tools > FTP Connections > "+New FTP"
  Enter: Name, Connection Type, User Name, Password, Host, Destination Path
  Click Save > Test with "Test FTP Connection" button

![Test FTP Connection button](https://cdmshelp.veeva.com/gr/img/edc-tools/ftps/system-tools-test-connection.png)
  Note: Unique names required across vault

![Sort By menu for Definitions](https://cdmshelp.veeva.com/gr/img/workbench/export/sort-by-menu.png)

EXPORT DEFINITIONS TAB - COLUMNS:
  Name          - Title; clock icon for scheduled exports
  Status        - Draft or Published
  Listings      - Count of data listings
  Type          - Custom or Raw
  Created On    - Timestamp and creator
  Last Modified - Timestamp and modifier
  Latest Package - Status, timestamp, Download button

![Sort By menu for Packages](https://cdmshelp.veeva.com/gr/img/workbench/export/sort-by-menu-packages.png)

EXPORT PACKAGES TAB - COLUMNS:
  Name         - Title, generation date/time, listing count
  Type         - Export Definition type
  Processed By - User name and date/time
  Status       - In Progress, Complete, or Error; Download when Complete

VIEWING EXPORT ERRORS:
  Step 1. Export > Packages
  Step 2. Locate failed package
  Step 3. Click "View Issue Log"

![View Issue Log icon](https://cdmshelp.veeva.com/gr/img/workbench/export/view-issue-log.png)
  Step 4. Issues panel lists errors
  Step 5. Optional: Click "Download" for issue log CSV
  Step 6. Click "Close"

MANIFEST.JSON IN EXPORT PACKAGES:
  Contents include:
    - CQL description for each file
    - Column listings with descriptions
    - Item attributes: Name, Type, Item Type, Item Label, Source, Form
    - Codelist Items: Codes and Decodes
    - Blinded attribute indicators (for blinded exports)
"""
},

"export_audit_log": {
    "title": "Export Audit Log",
    "keywords": ["export audit", "export log", "export history", "export packages log", "export listings log"],
    "content": """
EXPORT AUDIT LOG
==================

CDB records audit events for exports on the Export > Audit Log page.
Introduced in the 22R2 release (August 2022).

REQUIRED PERMISSIONS:
  Workbench Tab, View Export
  Default roles: CDMS Data Manager, CDMS Lead Data Manager, CDMS Super User
  Restricted Data Access required if study contains restricted data

ACCESSING THE EXPORT AUDIT LOG:
  Step 1: Navigate to the Export area:
    - Navigation Drawer > Export, OR
    - Studies page > Study menu > Export

![Export in Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/export/navigation-drawer-export.png)

![Export in Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/export/study-menu.png)

  Step 2: Click the "Audit Log" subtab in the header

![Audit Log subtab](https://cdmshelp.veeva.com/gr/img/workbench/export/audit-log/access-subtab.png)

THREE LOG TYPES (select from dropdown):

![Log Types dropdown](https://cdmshelp.veeva.com/gr/img/workbench/export/audit-log/log-types.png)

  EXPORTS LOG - Tracks Export Definition events:
    - Creation (count shown; CSV download shows full list)
    - Blinded/Unblinded status assignment
    - Listing modifications (additions/removals)
    - Deletion
    - Schedule creation, modification, deletion
    - Delivery enabled/disabled
    - FTP connection modifications
    Columns: Log Types, Timestamp (UTC), Export ID, Export, Type, User, Event

  EXPORT PACKAGES LOG - Monitors package activities:
    - Package generation initiation
    - Package downloads
    Columns: Log Types, Timestamp (UTC), Export ID, Export, Type,
             Package ID, Package, User, Event

  EXPORT LISTINGS LOG - Monitors Export Listing generation:
    Columns: Log Type, Timestamp (UTC), Export ID, Export, Type,
             Package ID, Package, Export Listing ID, Export Listing, User, Event

FILTERING:
  Step 1: Navigate to Export > Audit Log
  Step 2: Select or enter a Start Date
  Step 3: Select or enter an End Date (maximum 90-day range)
  Step 4: Click "Apply"
  Default: current day, sorted by Timestamp descending

SORTING: Click any column header to sort by that column

DOWNLOADING:
  Step 1: Click the "Download" button

![Download button](https://cdmshelp.veeva.com/gr/img/workbench/export/audit-log/download-button.png)

  Step 2: Save CSV: "{Study_Name}-Export_Audit_Trail-{DateTime}.csv"
  NOTE: Downloaded files sorted by Timestamp descending
"""
},

"sff_api": {
    "title": "Study File Format (SFF) API",
    "keywords": ["sff", "study file format", "api", "full extraction", "incremental extraction", "programmatic", "manifest"],
    "content": """
STUDY FILE FORMAT API
=======================

REQUIRED PERMISSIONS:
  Study File Format API Access (includes Restricted Data Access by default)
  Workbench Tab (for incremental exports in Workbench studies)
  Default role: CDMS Super User

EXTRACTION TYPES:
  FULL:        Complete dataset, available every 24 hours at 12:00 PM UTC
  INCREMENTAL: Changes only, available every 15 minutes

ENABLING SFF:
  Step 1: Tools > EDC Tools > Study Settings

![SFF Tools dropdown](https://cdmshelp.veeva.com/gr/img/workbench/export/sff-tools-dropdown.png)

  Step 2: Click Edit
  Step 3: Set "Enable Study File Format API" = Yes

![SFF settings radio button](https://cdmshelp.veeva.com/gr/img/workbench/export/sff-settings-radio-button.png)

  Step 4: Save. Wait for first full package before accessing API.
  NOTE: TST environments get 30-day access; disabled without activity.

WORKFLOWS:

![Initial enablement workflow](https://cdmshelp.veeva.com/gr/img/workbench/export/initial_enablement_workflow.png)

![Normal operations workflow](https://cdmshelp.veeva.com/gr/img/workbench/export/normal_operations_workflow.png)

![Post-production design changes](https://cdmshelp.veeva.com/gr/img/workbench/export/post_production_study_design_changes.png)

PACKAGE STRUCTURE:
  manifest.json + /data folder with CSV files
  File naming: Study_Name_SFF_Full/Incremental_YYYY_MM_DD_HH_MM_SS

MANIFEST.JSON contains 4 blocks:
  1. Operational Data - system files
  2. Reference Data - reference files
  3. Clinical Data - filename, source, form, column definitions
  4. Study Design - eventgroups, events, forms, itemgroups, codelists, units

CLINICAL DATA STANDARD HEADERS:
  STUDYNAME, SITECOUNTRY, SITENUM, SUBJID, EGROUPNAME, EGSEQ,
  EVENTNAME, FORMNAME, FSEQ, IGSEQ, FORMSTATUS, CREATEDDT,
  FIRSTSUBMITDT, LASTSUBMITDT, FORMLASTMODDT, ROWWRITEDT, ROWID

SYSTEM DATASETS:
  SYS_EVENTS.csv, SYS_FORMS.csv, SYS_SUBJECTS.csv, SYS_ILB.csv,
  SYS_LINKS.csv, SYS_SITES.csv, SYS_PD.csv
  QUERIES.csv, QUERY_MSGS.csv (use QUERYID as mapping key)

INCREMENTAL DATA:
  - Available every 15 minutes
  - Blank files generated when no changes (headers only)
  - Handle changes as "Upsert" (update if exists, insert if new)
  - DELETES.csv tracks deleted rows (use Row ID to identify)
  - Process packages in order of created_date

DESIGN CHANGES:
  When study design changes, full_required=true in API response.
  Incremental packages stop until next full package is published.
  Packages may be empty for ~48 hours during transition.

BEST PRACTICES:
  1. Use code to access data programmatically (not manual reading)
  2. Track changes via Row ID and Deletes file (upsert logic)
  3. Map reference data using Labels and Override Labels files
  4. Process packages in order of created_date
  5. Retrieve full package for: initial setup, system refresh, 3PD data

LIMITATIONS:
  - SFF does not support OpenEDC studies
  - Column order in manifest not guaranteed (map programmatically)
  - Operational/reference files aggregate across sources without source IDs
"""
},

"deployments": {
    "title": "Managing Deployments",
    "keywords": ["deploy", "deployment", "approve", "draft", "ready for approval", "approved", "tst", "production", "deploy enabled"],
    "content": """
MANAGING DEPLOYMENTS
======================
See "HOW TO: Deploy" scenario for full step-by-step.

REQUIRED PERMISSIONS:
  Manage Deployments + View All Listings
  Default role: CDMS Super User

FEATURE ENABLEMENT:
  Pre-21R3 studies: Manual enablement required from TST environment
  Post-21R3 studies: Automatically enabled

![Deploy Enabled column](https://cdmshelp.veeva.com/gr/img/workbench/deployment/deploy-enabled-column.png)

ACCESSING DEPLOYMENTS:

![Deployments from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/deployment/navigation-drawer-deployment.png)

![Deployments from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/deployment/study-menu.png)

![Deployment tab with subtabs](https://cdmshelp.veeva.com/gr/img/workbench/deployment/deployment-tab.png)

APPROVAL FLOW:

![Draft badge](https://cdmshelp.veeva.com/gr/img/workbench/deployment/draft-badge.png)

![Ready for Approval badge](https://cdmshelp.veeva.com/gr/img/workbench/deployment/ready-badge.png)

![Approved badge](https://cdmshelp.veeva.com/gr/img/workbench/deployment/approved-badge.png)

  Draft -> Ready for Approval -> Approved -> Deploy
  Saving changes to an Approved object reverts it to Draft.

CHANGING STATUS:
  Step 1: Open the listing, check, or view
  Step 2: Click the Status dropdown
  Step 3: Select "Ready for Approval" (optional reason) > Save

![Change status to Ready](https://cdmshelp.veeva.com/gr/img/workbench/deployment/change-status-to-ready-for-approval.png)

  Step 4: After review, open again > Status > "Approved" (optional reason) > Save

![Change status to Approved](https://cdmshelp.veeva.com/gr/img/workbench/deployment/change-status-to-approved.png)

DEPLOYING LISTINGS & CHECKS:
  Step 1: Navigate to Deployments tab
  Step 2: Click "Approved Listings" subtab
  Step 3: Select checkboxes (up to 25 per page)

![Select listings for deploy](https://cdmshelp.veeva.com/gr/img/workbench/deployment/select-all-listings.png)

  Step 4: Click "Deploy" > (optional reason) > "Confirm"

![Deploy listings](https://cdmshelp.veeva.com/gr/img/workbench/deployment/deploy-listings.png)

DEPLOYING VIEWS:
  Step 1: Navigate to Deployments > "Approved Views" subtab
  Step 2: Select checkboxes > "Deploy" > "Confirm"

![Deploy views](https://cdmshelp.veeva.com/gr/img/workbench/deployment/deploy-views.png)

DEPLOYMENT STATUSES:
  Queued -> In Progress -> Deployed (success) or Error

![Deployed status](https://cdmshelp.veeva.com/gr/img/workbench/deployment/deploy-status.png)

APPROVAL LOGS:
  Object menu > "Approval Logs" > download CSV

![Approval Logs](https://cdmshelp.veeva.com/gr/img/workbench/deployment/approval-logs.png)

  Contains: vault ID, status changes, timestamps, user actions, CQL syntax

MONITOR PROGRESS:
  Deployments > "Packages" subtab shows deployment history

BEST PRACTICES:
  1. Download object summary logs from TST before enabling deployment
  2. Download production object summary before deploying
  3. For Review Listings: Download CSV before deploying CQL changes
     (deployment clears review progress)

IMPORTANT:
  - "Name, Category & Source" changes create new listings; old versions
    need manual deletion
  - Failed deployments require Veeva Services support
"""
},

"cloning": {
    "title": "Cloning Objects Between Studies",
    "keywords": ["clone", "cloning", "copy study", "clone package", "tst", "clone enabled"],
    "content": """
CLONING OBJECTS BETWEEN STUDIES
=================================

Clone listings, checks, and views between TST (test) studies to maintain
consistency and save setup time for studies sharing similar designs.
The cloning feature is ONLY available between TST studies.

REQUIRED PERMISSIONS:
  Workbench Tab    - Access Data Workbench
  CDB Tools        - Access CDB Tools area
  Default roles: CDMS Lead Data Manager, CDMS Data Manager

PHASE 1: ENABLE CLONING (in the SOURCE study)
  Step 1: Navigate to the source study's Admin area
  Step 2: Select "Set Clone Property" from Admin menu

![Set Clone Property menu](https://cdmshelp.veeva.com/gr/img/workbench/admin/set-clone-property.png)

  Step 3: Check "Clone Enabled" checkbox

![Clone Enabled checkbox dialog](https://cdmshelp.veeva.com/gr/img/workbench/admin/set-clone-property-dialog.png)

  Step 4: Click Save
  TIP: You can also apply this property to all TST studies from Configuration.

PHASE 2: CREATE CLONE PACKAGE (in the TARGET study)
  Step 1: Navigate to target study's Tools > Clone Packages
  Step 2: Click "Clone from Study"

![Clone from Study button](https://cdmshelp.veeva.com/gr/img/workbench/tools/clone-from-study-button.png)

  Step 3: Select the source study from dropdown
  Step 4: Drag desired items from "Source Study" to "Target Study":
          - Study Listings
          - Checks
          - Views
  Step 5: Click "Submit" (triggers automatic validation)

PHASE 3: REVIEW & IMPORT
  Step 1: Navigate to Tools > Clone Packages > "Ready for Review"
  Step 2: Click the package name to open it
  Step 3: (Optional) Click "Download" to export validation summary as CSV
  Step 4: Resolve any incompatibilities:
          - Enter new Name for duplicate objects
          - Select "Replace target" from menu for conflicts
          - Hover over row and click remove icon to delete items
  Step 5: Click "Import Clone"

POST-IMPORT:
  All imported objects arrive in "Draft" status.
  They must go through the standard approval workflow before deployment.
  TIP: For incompatible review listings, disable reviews before modification.
"""
},

# ── MONITORING & ADMIN ───────────────────────────────────────────────────────

"clean_patient_tracker": {
    "title": "Clean Patient Tracker",
    "keywords": ["clean patient", "patient tracker", "subject grid", "clean status", "overdue", "sdv", "subject report"],
    "content": """
CLEAN PATIENT TRACKER
=======================

A centralized, subject-focused interface for evaluating patient data quality.
Replaces manual tracking methods like spreadsheets.

REQUIRED PERMISSIONS:
  View All Listings, Workbench Tab
  Default roles: CDMS Lead Data Manager, CDMS Data Manager
  Restricted Data Access required for restricted data studies

ACCESSING: Via Study menu, Navigation Drawer, or Subjects page

CLEAN STATUS CRITERIA:
  A subject is CLEAN (true) when ALL of these are met:
    1. All open/answered queries closed
    2. All data checks completed successfully
    3. All review listings completed (no new/in-progress rows)
    4. Source Data Verification (SDV) complete
    5. All medical terms coded

SUBJECT GRID:

![Subject grid and charts view](https://cdmshelp.veeva.com/gr/img/workbench/subjects/subject-grid-charts.png)

![Subject grid detail](https://cdmshelp.veeva.com/gr/img/workbench/subjects/cleaning-grid.png)

  COLUMNS:
  Subject Name       | Subject ID (links to casebook in Veeva EDC Review)
  Subject Status     | Current subject status
  Country            | Study country assignment
  Arm / Cohort       | Treatment arm and cohort (blank if none)
  Site               | Site number
  Latest Event       | Most recent event by entered date
  In-Progress Forms  | Count of in-edit forms; SAE alerts recommended
  Overdue Events     | Events past planned date with NULL/unentered status
  Overdue Forms      | Forms past due date, unsubmitted
  Incomplete SDV     | SDV-required items outstanding
  Open Queries       | Count of open queries (clickable for filtered listing)
  Answered Queries   | Count of answered queries (clickable)
  Uncoded Terms      | Terms with Open/Uncoded/Rejected/Noncurrent status
  Incomplete Reviews | Count of incomplete review listings (links to Dashboard)
  Incomplete Checks  | Active checks failing to run as scheduled
  Clean              | "true" or "false" status
  Summary            | Subject signature, freeze, and lock status

CHARTS:

  SITE CHART (bubble chart):

![Site Chart](https://cdmshelp.veeva.com/gr/img/workbench/subjects/subjects-site-chart.png)

    X-axis: % subjects with overdue data/in-progress forms
    Y-axis: % subjects requiring cleaning
    Bubble size: total subject count | Bubble color: country

  SUBJECT STATUS CHART:

![Subject Status Chart](https://cdmshelp.veeva.com/gr/img/workbench/subjects/subject-status-chart.png)

    Shows subjects requiring cleaning by current status

  INTERACTIVE: Click chart elements to cross-filter other charts and grid.
  Maximize charts for detailed view. Zoom controls on Site Chart.

FILTERING:

  BY SITE:

![Filter panel](https://cdmshelp.veeva.com/gr/img/workbench/subjects/cpt-filter-panel.png)

    Click site name to filter entire view; click again to deselect

  BY COLUMN:
    Step 1: Hover column header > click Filter icon
    Step 2: Select Operator under Condition
    Step 3: Enter Value (static only)
    Step 4: Click OK

  OPERATORS: =, !=, >, <, >=, <=, BETWEEN...AND..., IN(), NOT IN(),
    IS NULL, IS NOT NULL, CONTAINS, DOES NOT CONTAIN, STARTS WITH, ENDS WITH

  BY SUMMARY & SUBJECT STATUS:
    Hover column > Filter icon > "Select Values" > check desired values > OK

SORTING: Hover column header > Filter icon > Ascending or Descending

![Reset sort button](https://cdmshelp.veeva.com/gr/img/workbench/subjects/cpt-reset-button.png)

REPORTS:

  SUBJECT REPORT:

![Download Subject Report](https://cdmshelp.veeva.com/gr/img/workbench/subjects/download-subject-report.png)

    Subjects menu > "Download Subject Report" > save CSV
    Reflects current filtered grid view

  FORM & EVENT REPORTS:

![Generate Reports button](https://cdmshelp.veeva.com/gr/img/workbench/subjects/generate-reports-events-forms.png)

    Click "Generate Reports" (top-right) > refresh page > click "Reports"
    to download ZIP. Generated hourly; one report per hour limit.

![Reports download button](https://cdmshelp.veeva.com/gr/img/workbench/subjects/reports-button.png)
"""
},

"review_dashboard": {
    "title": "Review Dashboard",
    "keywords": ["dashboard", "review dashboard", "progress report", "object summary", "deletion log", "review progress"],
    "content": """
REVIEW DASHBOARD
==================

The Review Dashboard shows review progress for all Review Listings
with summary metrics, query charts, and downloadable reports.

REQUIRED PERMISSIONS:
  Workbench Tab
  Default roles: CDMS Data Manager, CDMS Lead Data Manager, CDMS Super User
  Restricted Data Access required if study contains restricted data

ACCESSING THE DASHBOARD:
  Method 1: Navigation Drawer > Dashboard
  Method 2: Studies page > Study menu > Dashboard
  Method 3: Click the Study Name in the Breadcrumb menu

![Dashboard from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/navigation-drawer-dashboard-clinical-data.png)

![Dashboard from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/study-menu.png)

DASHBOARD COMPONENTS:

  REVIEW LISTINGS GRID:
    Shows progress bars and status for each review-enabled listing.
    Click any listing title to open its results.

![Review Listing progress bars](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/listing-progress.png)

    Columns: Review (title), Category, Record Count, Not Reviewed,
    In Progress, Reviewed, Known Discrepancy, w/ Change,
    w/ Answered Queries, w/ Open Queries, Data Refreshed

  CHECK SUMMARY WIDGET:
    Tracks queries and PDs created by automated checks.

![Query Summary widget](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/query-summary.png)

    Query metrics: Invalid/Skipped checks, Total Queries Generated,
    Open, Discrepancies, Answered, Closed counts
    PD metrics: Active, Inactive, Total Protocol Deviations opened
    All status links are clickable to navigate to associated listings.

  QUERY CHARTS:

![Outstanding Queries donut chart](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/outstanding-queries.png)

    Outstanding Queries: Donut chart with Open vs Answered distribution
    Subjects with Outstanding Queries by Status: Stacked bar chart
    (Pre Screen, Randomized, In Screening, Screen Failure, Enrolled, Withdrawn)

SHOWING/HIDING PANELS:
  Hide Summary: Click Close button in Summary panel
  Show Summary: Click "Summary" button to restore

![Hide Summary](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/hide-summary.png)

![Show Summary button](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/summary-button.png)

  Hide Query Charts: Click "Hide Queries" button

![Hide Queries](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/hide-queries.png)

  Show Query Charts: Click "Show Queries" button

![Show Queries](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/show-queries.png)

QUICK FILTERS (by listing status):
  Not Started | In Progress | Invalid | Complete | w/ Warnings | Disabled
  Click a filter to apply; click "X" to remove individual filters.

![Remove filter](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/remove-review-status-filter.png)

  Click "Reset" to clear all filters.

![Reset button](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/reset-button.png)

SORTING & FILTERING COLUMNS:
  Step 1: Hover over column header to reveal Sort & Filter button
  Step 2: Click Sort & Filter icon
  Sort: Expand "Sort by" > select Ascending or Descending
  Filter: Expand "Condition" > select Operator > enter Value > Click OK
  Reset: Open Sort & Filter > Click "Clear"

REFRESH:
  Dashboard refreshes every 60 minutes or on new data packages.
  Query charts update continuously. Review Status after next refresh.

DOWNLOADS:

  PROGRESS REPORT:
    Step 1: Click Dashboard menu (three-dot icon)
    Step 2: Select "Download Progress Report"
    Step 3: Wait for completion notification
    Step 4: Click download link in bottom-left

![Download Progress Report](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/download-progress-report.png)

    Contains: listing title, category, objective, review progress %,
    reviewed/not reviewed/in progress/known discrepancy counts, listing
    review status, answered/open queries, last run/refresh, threshold counters

  OBJECT SUMMARY:
    Dashboard menu > "Download Object Summary"

![Download Object Summary](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/download-object-summary.png)

    CSV with: Vault ID, Study Name, Object ID, Type, Source(s), Object Name,
    Category, Description, CQL Syntax, Created/Modified/Approved/Deployed metadata

  DELETION LOG:
    Dashboard menu > "Download Deletion Log"

![Download Deletion Log](https://cdmshelp.veeva.com/gr/img/workbench/dashboard/download-deletion-log.png)

    Comprehensive audit trail for deleted objects with deletion metadata

NOTE: Admins can schedule recurring progress reports to email lists.
See "CDB Administration" topic for setup.
"""
},

"open_edc": {
    "title": "OpenEDC: Third Party EDC Studies",
    "keywords": ["open edc", "openedc", "external edc", "third party edc", "external study", "primary source"],
    "content": """
OPENEDC: THIRD PARTY EDC STUDIES
===================================

OpenEDC allows using CDB Workbench with third-party EDC applications.
No data collection or study design in Veeva EDC required.
User management still occurs through Veeva EDC.

PREREQUISITES:
  - Contact Veeva representative to activate OpenEDC in your vault
  - Create a Study record in Veeva EDC using the "External" study type
  - Establish users and assign roles through Clinical Data

REQUIRED PERMISSIONS:
  Permission                 | Purpose
  ──────────────────────────────────────────────────────────
  Workbench Tab              | Access Data Workbench
  API Access                 | Use Vault EDC API (required for CDB)
  View Import                | Access Import page
  Approve Import             | Approve/reject import packages with changes
  Download Import Package    | Retrieve import packages
  Manage Sources             | View and manage third-party sources
  Restricted Data Access     | View restricted data (if applicable)
  Default roles: CDMS Lead Data Manager, CDMS Super User

CONFIGURATION:
  Creating an external EDC study in Studio establishes the Study record.
  CDB makes API calls to verify Study existence and user permissions.
  No data transfers from Veeva EDC to CDB occur.

MANIFEST CONFIGURATION:
  The manifest.json must include "primary_source": true:
  {
    "study": "studyName",
    "source": "External_EDC",
    "primary_source": true
  }
  In the CDB Manifest Builder, select the "Primary Source" checkbox.

![Primary Source checkbox](https://cdmshelp.veeva.com/gr/img/workbench/primary-source-checkbox.png)

SITES & SUBJECTS:
  CDB generates Sites and Subjects from your import CSV data.
  Only these context variables available:
    @HDR.Site.Name
    @HDR.Subject.Name

IMPORTANT: Veeva EDC always acts as Primary Source for its own studies.
  Importing a 3PD package as Primary Source for an EDC study generates P-030 error.

UNSUPPORTED FEATURES IN OPENEDC:
  - Unit Codelists (use separate coded/decoded columns instead)
  - Event and Item Group Labels (Form/Item labels ARE supported)
  - Key Mappings for primary sources (available for 3PD sources within OpenEDC)
  - Protocol Deviations (requires study design in Veeva EDC)
  - Clean Patient Tracker
  - Study File Format (SFF) API (supports 3PD studies with existing EDC data)
"""
},

"unblinding_rules": {
    "title": "Unblinding Rules",
    "keywords": ["unblinding", "unblind", "conditional unblinding", "blinding rules", "mask", "restricted"],
    "content": """
UNBLINDING RULES
==================

Unblinding Rules allow conditional unblinding of data from third-party
sources. When the rule evaluates as true, CDB unblinds the selected Items.

PREREQUISITE: Enable the Mask Blinded Data feature in your vault first.

REQUIRED PERMISSIONS:
  Manage Sources          - View and manage third-party data sources
  Manage Unblinding Rules - Create and manage conditional unblinding rules
  Workbench Tab           - Access Data Workbench
  Restricted Data Access  - Required if study contains restricted data
  Default roles: CDMS Lead Data Manager, CDMS Super User

ACCESSING UNBLINDING RULES:
  Step 1: Navigate to Import > Sources
  Step 2: Hover over the Source to display Source Actions menu
  Step 3: Select "Unblinding Rules"

UNBLINDING RULES PAGE COLUMNS:
  Form              | Form name (click to open rule configuration)
  Configured Rules  | Green checkmark if rule is configured
  Status            | Warning icon if rule contains errors
  Rule Created Date | Creation timestamp
  Last Modified Date| Most recent modification timestamp
  Last Modified By  | Username of last modifier
  Last Date Applied | Most recent application timestamp

CREATING AN UNBLINDING RULE (one rule per form, up to 6 groups):
  Step 1: From Unblinding Rules, select the Form
  Step 2: Choose an Item
  Step 3: Select an Operator (varies by data type)
  Step 4: Enter comparison Value
  Step 5: Repeat steps 2-4 for additional conditions within group
          (conditions within a group use AND logic)
  Step 6: Click "Add Group" for additional groups
          (groups evaluate using OR logic)
  Step 7: Drag Items from "Items to Unblind" to "Select Items to Unblind"
          (or click "Select All" for all Items)
  Step 8: Click "Save"

EDITING: Open rule > Click "Edit" > modify > "Save"

OPERATORS BY DATA TYPE:
  Text:          Equals, Is not equal to, Contains, In, Not in
  Integer/Float: Equals, !=, <, <=, >, >=, In, Not in
  Date/Datetime: Equals, !=, <, <=, >, >=
  Boolean:       Equals, Is not equal to

IMPORTANT:
  - Rules evaluate during IMPORT, not upon creation
  - New/edited rules don't apply to already-imported data
  - Rules activate during import processes or new package imports
"""
},

"configuring_core_listings": {
    "title": "Configuring Core Data Listings",
    "keywords": ["configure core", "core listing config", "header columns", "date format", "uom", "code decode", "vault level"],
    "content": """
CONFIGURING CORE DATA LISTINGS
=================================

Vault-level configuration for Core Listing format and study attributes.
Establishes standardized formats across ALL Core Listings, eliminating
repetitive individual setup.

REQUIRED PERMISSIONS:
  Configure CDB functional permission, Workbench Tab
  Default role: CDMS Super User or Vault Owner
  Restricted Data Access required for restricted data studies

ACCESSING CONFIGURATIONS:
  Step 1: Open Navigation Drawer (hamburger menu)
  Step 2: Select "Configurations" from the CDB menu

![Navigation Drawer - Configurations](https://cdmshelp.veeva.com/gr/img/workbench/configurations/nav-drawer.png)

![Configurations workspace](https://cdmshelp.veeva.com/gr/img/workbench/configurations/all.png)

STEP 1: DEFINE HEADER COLUMNS
  Configures which @HDR contextual properties appear in Core Listings.

  Default Selected: Study.Name, Site.Name, Site.PI, Event.Name,
    Event.Date, Event.Status, Subject.Name, Subject.Status

  To configure:
    - Click "Expand" to reveal column options per header context
    - Drag columns from Available to Selected (or drag entire contexts)
    - Click "Remove" to delete columns
    - Use "Move Up" / "Move Down" buttons to reorder
    - Click "Next" when finished

![Column selection animation](https://cdmshelp.veeva.com/gr/img/workbench/configurations/select-columns.gif)

  NOTE: CDB only includes @HDR.EventGroup.SeqNbr when the Event Group
  is repeating. Non-repeating Event Groups exclude this automatically.

STEP 2: DEFINE CORE DEFAULT
  Sets vault-wide defaults for date formats, UOM fields, and code/decode.

  DATE FORMAT OPTIONS (each adds a separate listing column):
    Format     | Column Name
    ────────────────────────
    Imputed    | ITEM
    Raw        | ITEM_RAW
    SDTM       | ITEM_SDTM

  UOM FIELD OPTIONS (minimum one required):
    Field Type        | Column Output
    ──────────────────────────────────
    Value             | ITEM
    Unit              | ITEM_UOM
    Translated Value  | ITEM_TRANSLATED
    Translated Unit   | ITEM_UOM_TRANSLATED
    NOTE: Selecting "Translated Unit" auto-includes translated value column.

  CODE/DECODE OPTIONS:
    - Codes only (ITEM)
    - Decodes only (ITEM)
    - Both (two columns)

STEP 3: REVIEW, APPROVE & APPLY
  Recommended workflow: Draft -> Ready -> Applied

  Mark as Ready:
    Status dropdown > "Ready" > (optional Reason) > Save

![Mark as Ready](https://cdmshelp.veeva.com/gr/img/workbench/configurations/mark-as-ready.png)

  Apply Configuration:
    Status dropdown > "Apply" > (optional Reason) > Save
    All Core Listings in the vault immediately reflect changes.

![Apply configuration](https://cdmshelp.veeva.com/gr/img/workbench/configurations/apply.png)

![Applied status](https://cdmshelp.veeva.com/gr/img/workbench/configurations/applied.png)

  Return to Draft: Status dropdown > "Draft" > Save

RESET: Click "Reset Configurations" button to restore system defaults

![Reset button](https://cdmshelp.veeva.com/gr/img/workbench/configurations/reset-configurations-button.png)

DOWNLOAD LOG: Available via Configurations menu dropdown

![Download Log](https://cdmshelp.veeva.com/gr/img/workbench/configurations/download-log.png)

  CSV includes: Vault ID, Configuration values, Last Modified By/On,
  Current Status, Transition comments
"""
},

"mask_blinded_data": {
    "title": "Mask Blinded Data",
    "keywords": ["mask", "blinded", "blind data", "blinding", "restricted data", "hide data"],
    "content": """
MASK BLINDED DATA
===================

Controls how blinded data displays in Workbench UI and exports.
Prevents unauthorized users from viewing sensitive blinded information.

REQUIRED PERMISSIONS:
  Workbench Tab, Configure CDB
  Default roles: CDMS Lead Data Manager, CDMS Super User
  Restricted Data Access required for restricted data studies

DEFAULT BEHAVIOR:
  Blinded data won't display anywhere in Workbench for users without
  the "Restricted Data Access" permission.

ENABLING MASKING:
  Step 1: Launch Workbench
  Step 2: Navigate to Configurations via Navigation Drawer
  Step 3: Select "Mask Blinded Data"

![Mask Blinded Data configuration](https://cdmshelp.veeva.com/gr/img/workbench/configurations/mask-blinded-data.png)

  Step 4: Toggle the enablement switch to "On"

![Masking enablement toggle](https://cdmshelp.veeva.com/gr/img/workbench/configurations/masking-enablement-toggle.png)

  Step 5: Choose one of three masking scope options:

![Define Masking Areas](https://cdmshelp.veeva.com/gr/img/workbench/configurations/define-masking-areas.png)

    - Mask Blinded Data Globally: Apply to both UI and export packages
    - Mask Blinded Data in the UI: Workbench interface only; exports unmasked
    - Mask Blinded Data for Exports: Export packages only; UI shows unmasked

  Step 6: Click Save

DISPLAY: Masked items show "BLINDED" instead of actual values.

EXPORT: Masked items convert to character data type, reflected in
  manifest.json and SAS data type.

CONDITIONAL UNBLINDING:
  If Conditional Unblinding is active, its criteria determines which
  data cells are masked across all studies in the vault.

WARNING: Disabling the feature resets ALL masking selections.
  You must reconfigure masking areas if you re-enable.
"""
},

"source_users": {
    "title": "Managing Source User Access",
    "keywords": ["source users", "data provider", "source access", "listing access", "user access", "admin users"],
    "content": """
MANAGING SOURCE USER ACCESS
==============================

Define data provider access to third-party sources for answering
CDB queries. Once configured, providers can access specific listings
related to their assigned sources.

REQUIRED PERMISSIONS:
  Workbench Tab, View Admin
  Default roles: Vault Owners, CDMS User Administrator, CDMS Super User
  Restricted Data Access required for restricted data studies

ACCESSING USERS PAGE:
  Method 1: Navigation Drawer > Admin (Users page displays by default)
  Method 2: Studies page > Study menu > Admin

![Admin from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/admin/navigation-drawer-admin.png)

![Admin from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/admin/study-menu.png)

USERS TABLE COLUMNS:
  Name          | First and last name
  Login         | User Name credential
  Email         | User email address
  Role          | All assigned Study Roles
  Access Level  | Permission level (Selected Listings, Selected Query Listings)
  Listing Types | Accessible listing types from Set Access panel
  Source Access  | Accessible sources from Set Access panel

CDB DATA PROVIDER ROLE:
  Includes: View Selected Listings, View Selected Query Listings,
  Answer 3rd Party Queries

  Data providers see limited Navigation Drawer: Studies, Listings, Queries

  Data providers CAN:
    - Enter comments on queries
    - Set query status to "Answered"
    - View only assigned sources and listing types

![Data Provider query view](https://cdmshelp.veeva.com/gr/img/workbench/admin/data-provider-view-all-queries.png)

![Data Provider answer view](https://cdmshelp.veeva.com/gr/img/workbench/admin/data-provider-view-answer.png)

  Data providers CANNOT:
    - Open or close queries
    - Edit source column
    - Access unlisted sources or listing types

LISTING TYPE CATEGORIES:
  Core Data Listings   - All auto-generated core listings (one per Form)
  Custom Listings      - Public custom listings only
  Core Query Listings  - Closed Queries, Outstanding Queries, Query Messages

ASSIGNING USER ACCESS:
  Step 1: Navigate to Admin > Users
  Step 2: Click a user's row to open "Set Access" panel

![Open user row](https://cdmshelp.veeva.com/gr/img/workbench/admin/users/open-user.png)

![Set Access panel](https://cdmshelp.veeva.com/gr/img/workbench/admin/users/set-access-panel.png)

  Step 3: Select one or more Sources
  Step 4: Select desired Listing Types
  Step 5: Click Save

SORTING & FILTERING:
  Hover column header > Sort & Filter button > Sort/Condition options
  Sortable/filterable columns: Name, Login, Email, Role

DOWNLOAD USER REPORT:
  Step 1: Navigate to Admin > Users
  Step 2: Click Admin menu
  Step 3: Select "Download User Report"

![Download User Report](https://cdmshelp.veeva.com/gr/img/workbench/admin/users/download-user-report.png)

  Step 4: Save CSV file
"""
},

"source_notifications": {
    "title": "Source Notification Subscriptions",
    "keywords": ["source notification", "import notification", "subscribe", "email notification", "notification subscription"],
    "content": """
SOURCE NOTIFICATION SUBSCRIPTIONS
====================================

Designate users to receive import notifications for data sources.
By default, only the user who initiated an import receives notifications.

REQUIRED PERMISSIONS:
  Workbench Tab, View Admin
  Default roles: CDMS User Administrator, CDMS Super User
  Restricted Data Access required for restricted data studies

ACCESSING SOURCE NOTIFICATIONS:
  Step 1: Navigation Drawer > Admin (or Study menu > Admin)

![Admin from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/admin/navigation-drawer-admin.png)

  Step 2: Click "Source Notifications" in header

![Source Notifications subtab](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/subtab-access.png)

AVAILABLE SOURCES:
  "All" - subscribes user to all sources in the study
  "EDC" - Electronic Data Capture source (default)
  New sources appear after first successful import for that source.

![Available sources](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/available-sources.png)

VIEWING SUBSCRIBED USERS:
  Step 1: Locate desired source
  Step 2: Click "View More"
  Step 3: Hovercard displays subscribed email addresses
  Step 4: Click elsewhere to close

![View More link](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/view-more.png)

SUBSCRIBING A USER (max 20 per source):
  Step 1: Locate target source
  Step 2: Click "Add/Edit"

![Add/Edit button](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/add-edit-button.png)

  Step 3: Enter user EMAIL (not username) in "Add email" field

![Enter email](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/enter-email.png)

  Step 4: Click "Add" or press Enter

![Add button](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/add-button.png)

  Step 5: Click elsewhere to close

NOTIFICATION TRIGGERS:
  - Package import (success or failure)
  - Reprocessing generates changes:
    - New subject/event added, site number changed
    - Subject/event removed from study

NOTIFICATION TYPES (toggle per source):
  Import Status    - Alerts on successful/failed imports
  Change Approval  - Alerts when reprocessing creates data changes

![Edit Source Notifications](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/edit-source-notifications.png)

REMOVING: Click "Add/Edit" > locate email > click "Remove"

![Remove button](https://cdmshelp.veeva.com/gr/img/workbench/admin/source-notifications/remove-button.png)

COMMON ERRORS:
  "Failed to subscribe: invalid email" - Use format: address@domain.com
  "Failed to subscribe: email already subscribed" - Remove first then re-add
"""
},

"export_notifications": {
    "title": "Export Notification Subscriptions",
    "keywords": ["export notification", "export alert", "package complete", "package error", "delivery failed"],
    "content": """
EXPORT NOTIFICATION SUBSCRIPTIONS
====================================

Subscribe users to receive email notifications about export package statuses.

REQUIRED PERMISSIONS:
  Workbench Tab, View Admin
  Default roles: CDMS User Administrator, CDMS Super User

ACCESSING EXPORT NOTIFICATIONS:
  Step 1: Navigation Drawer > Admin (or Study menu > Admin)

![Admin from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/admin/navigation-drawer-admin.png)

  Step 2: Click "Export Notifications" subtab in header

![Export Notifications subtab](https://cdmshelp.veeva.com/gr/img/workbench/admin/export-notifications/export-notifications-subtab.png)

NOTIFICATION STATUSES:

![Available statuses](https://cdmshelp.veeva.com/gr/img/workbench/admin/export-notifications/available-statuses.png)

  Package Complete        - "Export package has successfully generated"
  Package Error           - "Package failed to generate due to an error"
  Package Delivered       - "Package successfully generated and delivered"
  Package Delivery Failed - "Package generated but failed to deliver"
  All Statuses            - Receives all notification types

SUBSCRIBING (max 20 users per status):
  Step 1: Navigate to Admin > Export Notifications
  Step 2: Locate desired status
  Step 3: Click "Add/Edit"
  Step 4: Enter email address in "Add email" field (use email, NOT username)

![Add email field](https://cdmshelp.veeva.com/gr/img/workbench/admin/export-notifications/add-email.png)

  Step 5: Click "Add" or press Enter
  Step 6: Click elsewhere to close

REMOVING:
  Step 1: Click "Add/Edit" on the status
  Step 2: Locate email in user list
  Step 3: Click "Delete" next to that user

![Delete email](https://cdmshelp.veeva.com/gr/img/workbench/admin/export-notifications/delete-email.png)

  Step 4: Click "Close"
"""
},

"administration": {
    "title": "CDB Administration",
    "keywords": ["admin", "administration", "progress report", "log files", "source notification", "export notification", "user access", "inactive", "object summary", "deletion log", "schedule report"],
    "content": """
CDB ADMINISTRATION
====================

Study-level administration accessible via the Admin area in Workbench.
Covers progress reports, log files, cloning, user access, and notifications.

ACCESSING: Navigation Drawer > Admin (or Study menu > Admin)

![Admin from Navigation Drawer](https://cdmshelp.veeva.com/gr/img/workbench/admin/navigation-drawer-admin.png)

![Admin from Study Menu](https://cdmshelp.veeva.com/gr/img/workbench/admin/study-menu.png)

PROGRESS REPORTS:
  Schedule recurring delivery of progress reports to email addresses.
  Step 1: Admin menu > "Schedule Progress Report"

![Schedule Progress Report option](https://cdmshelp.veeva.com/gr/img/workbench/admin/schedule-progress-report-option.png)

  Step 2: Click "Edit"
  Step 3: Enable Schedule checkbox

![Select Schedule checkbox](https://cdmshelp.veeva.com/gr/img/workbench/admin/select-schedule-checkbox.png)
  Step 4: Choose Date, Time (UTC), Interval (Daily/Weekly/Monthly)
  Step 5: Enter email addresses (comma-separated) in Delivery field

![Enter email addresses for delivery](https://cdmshelp.veeva.com/gr/img/workbench/admin/enter-emails.png)

  Step 6: Click Save
  To stop: Uncheck Schedule checkbox > Save

LOG FILES (available only from Admin area):
  Object Summary: Admin menu > "Download Object Summary"

![Download Object Summary button](https://cdmshelp.veeva.com/gr/img/workbench/admin/download-object-summary.png)

    CSV with listings/views approval and deployment details
  Deletion Log: Admin menu > "Download Deletion Log"

![Download Deletion Log button](https://cdmshelp.veeva.com/gr/img/workbench/admin/download-deletion-log.png)

    Audit trail for deleted objects with deletion reasons

ENABLE CLONING:
  Step 1: Admin > "Set Clone Property"

![Set Clone Property](https://cdmshelp.veeva.com/gr/img/workbench/admin/set-clone-property.png)

  Step 2: Check "Clone Enabled" checkbox

![Clone Enabled dialog](https://cdmshelp.veeva.com/gr/img/workbench/admin/set-clone-property-dialog.png)

  Step 3: Click Save
  NOTE: Only available for TST (test) studies

USER ACCESS: Admin > Users
  Define which data providers can access which source listings.
  See "Managing Source User Access" topic for full details.

SOURCE NOTIFICATIONS: Admin > Source Notifications
  Designate users to receive import notifications per source.
  See "Source Notification Subscriptions" topic for details.

EXPORT NOTIFICATIONS: Admin > Export Notifications
  Subscribe users to export package status alerts.
  See "Export Notification Subscriptions" topic for details.

INACTIVE STUDIES:

![Inactivate Study action](https://cdmshelp.veeva.com/gr/img/workbench/studies/inactivate-study-action.png)

![Inactivate Study confirmation](https://cdmshelp.veeva.com/gr/img/workbench/studies/inactivate-study-confirmation.png)

  To inactivate: Workbench > Studies > hover study > "Inactivate Study" > Confirm
  Disables: incremental loads, 3PD reprocessing, OpenEDC loading,
  review listings/dashboards, checks, Clean Patient Tracker
  To reactivate: Studies > Inactive tab > hover > "Activate Study" > Confirm

![Activate Study action](https://cdmshelp.veeva.com/gr/img/workbench/studies/activate-study-action.png)

![Activate Study confirmation](https://cdmshelp.veeva.com/gr/img/workbench/studies/activate-study-confirmation.png)
"""
},

"cql_reference": {
    "title": "CQL Reference (Full)",
    "keywords": ["cql", "query language", "select", "from", "where", "join", "union", "function", "syntax", "hdr", "header", "form", "aggregate", "group by", "subquery", "describe", "show", "clinical query language", "compact", "unpivot", "cast", "formlink", "labs", "coding", "meddra", "whodrug"],
    "content": """
CQL REFERENCE - CLINICAL QUERY LANGUAGE
==========================================

CQL is Veeva's specialized query language for accessing clinical data
in CDB. It uses a clinical-aware SQL-like syntax.

BASIC STRUCTURE:
  SELECT [columns] FROM [forms] WHERE [conditions] ORDER BY [sort]

================= PROJECTION (SELECT) =================

  SELECT *                                    -- All columns in layout order
  SELECT Form.*                               -- All items from a specific form
  SELECT ItemGroup.*                          -- All items from item group
  SELECT @HDR, *                              -- All headers + all items
  SELECT @HDR.Subject.Name AS "Subject"       -- Column with alias
  SELECT DISTINCT col1                        -- Unique values only
  SELECT COMPACT @HDR, *                      -- Compact format (single col per item)

ALIASES:
  SELECT Demographics.DOB AS BirthDate FROM Demographics AS Demo
  -- Simplify names; required for multiple references to same form

================= HEADER PROPERTIES (@HDR) =================

  @HDR.Study:
    ID, Name, Label, Phase, LastModifiedDate, Status, Locked, OID, ExternalID

  @HDR.Site:
    ID, Name, Number, LastModifiedDate, PI, Country, CountryName,
    Timezone, Status, OID, ExternalID

  @HDR.Subject:
    ID, Name, LastModifiedDate, WithdrawnDate, Key, Status, ExternalID,
    Arm, Cohort, Substudy, EndOfStudyDate, EndOfTreatmentDate,
    EnrolledDate, InitialConsentDate, LostToFollowUpDate,
    RandomizedDate, ScreenedDate, ScreenFailedDate,
    StartedFollowUpDate, StartedTreatmentDate

  @HDR.Event:
    ID, Name, Label, LastModifiedDate, EventDateLastModifiedDate, Date,
    Status, Frozen, FrozenDate, Locked, LockedDate, Signed, SDV, DMR,
    OID, Dynamic, EventType, ChangeReason, PlannedDate, ExternalID,
    OpenQuery, AnsweredQuery, ClosedQuery, Version, VisitMethod,
    WindowStatus, DaysOutsideWindow, ExpectedForms, FormEntryOverdue

  @HDR.EventGroup:
    ID, Name, Label, RepeatLabel, SeqNbr, Type, ExternalID

================= FORM & ITEM GROUP PROPERTIES =================

  @Form:
    Name, Label, DataSource, SeqNbr, Status, ILB, ILBReason,
    SDV, DMR, Frozen, Locked, SDVDate, DMRDate, FrozenDate, LockedDate,
    LinkCreatedDate, LinkId, Signed, SignatureDate, CreatedDate,
    SubmissionDate, SubmissionCount, LastModifiedDate, Version,
    ID, ExternalID

  @ItemGroup:
    Name, SeqNbr

================= FROM CLAUSE (JOINS) =================

  Default join (Subject+Event): FROM Form1, Form2
  Subject-only join:            FROM Form1, Form2 ON SUBJECT
  Align modifier:               FROM Form1, Form2 ON SUBJECT ALIGN
  Unalign (default):            FROM Form1, Form2 ON SUBJECT UNALIGN

  Advanced Joins:
    LEFT JOIN  - all left + matching right
    RIGHT JOIN - all right + matching left
    INNER JOIN - only matching records

  Example:
    SELECT ae.AETERM, cm.CMTRT
    FROM AE AS ae LEFT JOIN CM AS cm
    ON ae.@Form.Subject.ID = cm.@Form.Subject.ID
    WHERE @Form.Status = 'submitted__v'

  TIP: Always join on ID values (indexed) not Names for performance.

  NOTE: ON SUBJECT does not return @HDR.EventGroup or @HDR.Event
  properties. COMPACT is incompatible with ON SUBJECT.

================= FORM LINK NOTATION =================

  @FormLink.<LinkName>.<ItemName>
  @FormLink.<LinkName>.<ItemGroupName>.<ItemName>

  Example:
    SELECT @HDR.Subject.Name, AETERM,
           @FormLink.ae_to_cm.CMTRT,
           @FormLink.ae_to_mh.MHSTDAT
    FROM AE

================= WHERE CLAUSE OPERATORS =================

  Comparison:  =, !=, >, <, >=, <=
  Logical:     AND, OR
  Null:        IS NULL, IS NOT NULL
  Boolean:     IS, IS NOT
  Sets:        IN(), NOT IN()
  Range:       BETWEEN ... AND ...
  Text:        CONTAINS, DOES NOT CONTAIN
  Pattern:     REGEXP 'pattern'

================= SUBQUERIES =================

  With IN:
    SELECT * FROM Randomization
    WHERE @HDR.Subject.ID IN (
      SELECT @HDR.Subject.ID FROM Demographics
      WHERE Sex = 'Female'
    )

  Subquery Joins:
    SELECT * FROM
      (SELECT ... FROM Form1) AS A,
      (SELECT ... FROM Form2) AS B

  In Functions:
    SELECT IF(Body_Temp < (SELECT AVG(Body_Temp) FROM Vitals),
              'Below', 'OK')
    FROM Vitals

================= AGGREGATE FUNCTIONS =================

  COUNT(), SUM(), AVG(), MIN(), MAX()
  STDDEV_POP(), STDDEV_SAMP(), VAR_POP(), VAR_SAMP()

  Require GROUP BY; filter with HAVING (not WHERE):
    SELECT @HDR.Site.Number, COUNT(@HDR.Subject.Name)
    FROM Demographics GROUP BY @HDR.Site.Number
    HAVING COUNT(@HDR.Subject.Name) > 100

================= CLINICAL FUNCTIONS =================

  SDV(item)               -- Source Data Verification (true/false)
  DMR(item)               -- Data Management Review (true/false)
  FROZEN(item)            -- Frozen state (true/false)
  LOCKED(item)            -- Locked state (true/false)
  SIGNED(item)            -- Signed state (true/false)
  STATUS(item)            -- Item/form completion status
  ILB(item)               -- Intentionally Left Blank (true/false)
  ILBREASON(item)         -- ILB change reason
  LABEL(item, ['locale']) -- Display label (optional locale)
  CODELABEL(item)         -- Code label display
  DESCRIPTION(item)       -- Metadata description
  HELPTEXT(item)          -- Help text
  HINTLABEL(item)         -- Hint label
  UOM(item)               -- Unit of measurement
  UOMTRANSLATED(item)     -- Translated (default) unit
  TRANSLATED(item)        -- Value in default unit
  LASTMODIFIEDDATE(item)  -- Last modified datetime
  FILL(item)              -- Fill value for NULLs (non-repeating only)
  QUERY(item, ['status']) -- Query metadata; filter by Open/Closed/Answered
  FormName(item)          -- Form name for the item
  FormSeqNbr(item)        -- Form sequence number
  ItemGroupName(item)     -- Item group name
  ItemGroupSeqNbr(item)   -- Item group sequence number
  FormEvents(Form1,Form2) -- All Event Names for specified forms

================= STRING FUNCTIONS =================

  CONCAT(item, 'string')               -- Concatenate
  CONCAT_WS(separator, item1, item2)   -- Concat with separator
  GROUP_CONCAT(item)                   -- Concatenate non-NULL values
  COALESCE(item1, item2, ...)          -- First non-NULL argument
  LENGTH(item)                         -- String length
  TRIM(item)                           -- Remove leading/trailing spaces
  LTRIM(item) / RTRIM(item)            -- Left/right trim
  UPPER(item) / LOWER(item)            -- Case conversion
  LEFT(item, len)                      -- Leftmost characters
  RIGHT(item, len)                     -- Rightmost characters
  MID(item, start, length)             -- Middle substring
  SUBSTR(item, start, length)          -- Substring
  REPLACE(item, 'old', 'new')          -- String replacement
  REGEXP 'pattern'                     -- Regular expression match

================= DATE & TIME FUNCTIONS =================

  DATE('date')            -- Extract day/month/year from datetime
  CURDATE()               -- Current date (YYYY-MM-DD)
  NOW()                   -- Current datetime (YYYY-MM-DD hh:mm:ss)
  YEAR(date), MONTH(date), WEEK(date), DAY(date)
  HOUR(time), MINUTE(time), SECOND(time)
  LAST_DAY(date)          -- Last day of the month

  Arithmetic:
    ADDDATE(date, days)
    ADDDATE(date, INTERVAL n UNIT)
    SUBDATE(date, days)
    SUBDATE(date, INTERVAL n UNIT)
    Units: MICROSECOND, SECOND, MINUTE, HOUR, DAY, WEEK, MONTH,
           QUARTER, YEAR, YEAR_MONTH, DAY_HOUR, etc.

  Differences:
    DATEDIFF(date1, date2)                -- Difference in days
    TIMESTAMPDIFF(unit, date1, date2)     -- Difference in specified unit

  Formatting:
    DATE_FORMAT(date, '%Y-%m-%d')         -- Custom format
    STR_TO_DATE('Jan 01, 2021', '%M %d, %Y')  -- Parse string to date

  Format Specifiers:
    %Y=4-digit year  %y=2-digit  %M=month name  %b=month abbr
    %m=month(01-12)  %d=day(01-31)  %e=day(1-31)  %j=day of year
    %H=hour24(00-23) %h=hour12(00-12) %i=minutes  %S=seconds
    %p=AM/PM  %W=weekday name  %a=weekday abbr  %w=weekday(0-6)
    %T=time 24hr  %r=time 12hr  %%=literal percent

  Clinical Date Functions:
    RAWDATE(item)             -- Date as entered (preserves unknowns)
    SDTMDATEFORMAT(item)      -- SDTM ISO 8601 format
    SiteNormalizedDate(item)  -- Converted to UTC

![SiteNormalizedDate function output across timezones](https://cdmshelp.veeva.com/gr/img/workbench/cql/sitenormalizeddate.png)

![RawDate function output preserving unknowns](https://cdmshelp.veeva.com/gr/img/workbench/cql/rawdate.png)

  Unknown Date Handling:
    Unknown(item) -- Returns M, D, H, or COMPLETE
    UnknownImpute(item, 'day', 'month', 'time')
      Day:   FIRST DAY, LAST DAY, MID DAY
      Month: FIRST MONTH, LAST MONTH, MID MONTH
      Time:  FIRST HOUR, LAST HOUR, MID HOUR
    Example: UnknownImpute(ae_start, 'FIRST DAY', 'FIRST MONTH', 'FIRST HOUR')

================= FLOW CONTROL =================

  IF(expression, true_value, false_value)

  CASE WHEN(expr1) THEN 'val1'
       WHEN(expr2) THEN 'val2'
       ELSE 'default' END

  IFNULL(item, default_value)

================= CODING FUNCTIONS (MedDRA/WHODrug) =================

  CODEDTERM(item, 'level')
    MedDRA levels: Primary Path, LLT, PT, HLT, HLGT, SOC
    WHODrug levels: Drug Name, Preferred Name, ATC4, ATC3, ATC2, ATC1

  CODEDCODE(item, 'level')
    MedDRA: LLTCD, PTCD, HLTCD, HLGTCD, SOCCD
    WHODrug: DrugCD, PreferredCD, ATC4CD, ATC3CD, ATC2CD, ATC1CD

  CODEDDICTREL(item)   -- Dictionary release version
  CODEDSTATUS(item)    -- Coding request status
  CODEDBY(item)        -- User who coded
  LASTCODED(item)      -- Last coded date

================= LABS FUNCTIONS =================

  SpecimenType(LBTEST)      -- Analyte specimen type
  TestingMethod(LBTEST)     -- Testing method
  LOINCCode(LBTEST)         -- LOINC code
  AnalyteCode(LBTEST)       -- SDTM name
  LabLocTitle(LBLOC)        -- Lab location title
  OverrideReason(LBOVRDNRLO/HI)  -- Override justification
  LabModifier(LabItem)      -- Returns: LT, LTE, GT, GTE, or null

================= REFERENCE DATA =================

  KEYMATCH(form_name, reference_object)  -- true/false key match

================= OTHER FUNCTIONS =================

  CAST(item AS type)  -- Types: BINARY, CHAR, DATE, DATETIME, TIME,
                      --        DECIMAL, SIGNED, UNSIGNED
  FIELD(item, val1, val2, ...)  -- Index position in list
  UNION / UNION ALL / UNION DISTINCT  -- Combine SELECTs (max 4000)
  UNPIVOT (col FOR items IN (a,b)) AS alias  -- Columns to rows

================= QUERY PROPERTIES (@QRY) =================

  @QRY.ID, .Age, .Name, .Status, .Category, .FirstMessage,
  .LatestMessage, .CreatedDate, .CreatedBy, .LastModifiedDate,
  .LastModifiedBy, .OriginSystem, .OriginName, .OriginID,
  .OriginUser, .OpenToReply, .RuleDef, .Team, .TriggerID,
  .CausedDataChange, .RowExternalID, .ClosedByCheck, .OpenToClose,
  .SiteCountry, .SubjectName, .SubjectStatus, .EventName,
  .EventDate, .FormName, .FormSource, .ItemName

  @QRYMSG.Status, .Text, .CreatedDate, .CreatedBy, .OriginSystem,
  .OriginID, .OriginUser, .MessageAction, .MessageActionType

================= OBSERVATION PROPERTIES (@OBS) =================

  @OBS.ID, .Status, .Category, .Age, .Name, .FirstMessage,
  .LatestMessage, .CreatedDate, .CreatedBy, .LastModifiedDate,
  .LastModifiedBy, .RowExternalID, .OriginSystem, .OriginName,
  .OriginID, .Assigned, .ItemName, .FormName, .FormSource,
  .EventName, .EventDate, .SubjectName, .SubjectStatus,
  .SiteNumber, .SiteCountry, .StudyName

  @OBSMSG.Text, .Status, .ID, .CreatedDate, .CreatedBy, .Assigned,
  .RowExternalID, .Name, .ItemName, .FormSource, .FormName,
  .FirstMessage, .Age, .EventName, .EventDate, .SubjectStatus,
  .SubjectName, .SiteNumber, .SiteCountry

  NOTE: @OBS/@OBSMSG can only combine with each other, not clinical data.

================= PROTOCOL DEVIATION (@PD) =================

  @PD.ID, .Summary, .DeviationDate, .IdentifiedDate,
  .Category.Name, .Category.Label, .Subcategory.Name,
  .Subcategory.Label, .Severity.Name, .Severity.Label,
  .Description, .Status, .Resolution, .Rule, .Source,
  .Form.Label/Name/ExternalID/SeqNbr,
  .ItemGroup.Label/Name/ExternalID/SeqNbr,
  .Item.Label/Name/ExternalID,
  .CreatedDate, .CreatedBy, .LastModifiedBy, .UserModifiedDate,
  .UserModifiedBy, .ChangeReason, .InactivatedBySystem,
  .LastInactivatedDate, .OriginSystem, .OriginID, .OriginName

================= EXPLORE COMMANDS =================

  SHOW STUDIES / EVENTGROUPS / EVENTS / FORMS
  SHOW CODELIST <ItemName> / VIEWS / REFERENCE

  DESCRIBE FORM <name> / HEADER / ITEMGROUP / ITEM / REFERENCE

  CALL Sys_Sites / Sys_Subjects / Sys_Events / Sys_Forms
  CALL Sys_ILB / Sys_Links / Sys_PD

================= INDEXED ATTRIBUTES (faster queries) =================

  @HDR: Subject.ID, Subject.Name, Event.ID, Event.Name,
        Site.Name, Site.Number
  @Form: ID, Status, Subject.ID, Subject.Name, Event.ID, Event.Name

================= RESULT STRUCTURE =================

  Column Order (SELECT *):
    Form Name > Form SeqNbr (if repeating) > Item Group >
    Item Group SeqNbr (if repeating) > Items (layout order)

  Wide (default): Each data item in its own column
  Compact: Data items consolidated into single columns

================= KEY CONSTRAINTS & KNOWN ISSUES =================

  - ORDER BY not supported for repeating item group items
  - COMPACT incompatible with ON SUBJECT joins
  - Cell highlighting disabled with DISTINCT, COMPACT, and UNPIVOT
  - UNPIVOT cannot be in subqueries or UNION operations
  - Advanced joins cannot join reference data to other data
  - Labs/Coding functions require forms configured with Veeva Coder
  - @OBS/@OBSMSG cannot combine with clinical data
  - Comments use double-dash: -- comment text
"""
},

"troubleshooting": {
    "title": "Troubleshooting & Common Issues",
    "keywords": ["troubleshoot", "problem", "issue", "help", "not working", "stuck", "fix", "resolve", "wrong", "missing", "failed", "failing"],
    "content": """
TROUBLESHOOTING
=================

For specific error messages or situations, PASTE THE EXACT MESSAGE
you see in CDB into this assistant and I'll give you targeted steps.

COMMON SCENARIOS (type these for detailed help):
  "this source has changes that requires an approval"
  "listing shows no data"
  "listing invalid"
  "can't create query"
  "can't close query"
  "my import failed"
  "csv looks garbled"
  Any error code: P-001, F-001, D-002, D-003, etc.

GENERAL TIPS:
  1. Always check your permissions first
     - Most actions require specific functional permissions
     - Ask your admin to check your role assignments
  2. Check CQL syntax if listings/checks/views show errors
     - Use DESCRIBE and SHOW to explore your study structure
     - Look for the red error banner in the CQL Editor
  3. Download logs when imports or exports fail
     - Import > Packages > Package menu > "Download Logs"
     - Export > Packages > View Issue Log
  4. Check data hasn't been filtered out
     - Review the WHERE clause in your CQL
     - Try temporarily removing filters
  5. Verify data has been imported successfully
     - Check Import > Packages for your source
     - Look for "Complete" status
  6. For persistent issues, contact Veeva Support

QUICK DIAGNOSTIC CHECKLIST:
  [ ] Do you have the right permissions?
  [ ] Is the import status "Complete"?
  [ ] Is the CQL correct? (check for red error banner)
  [ ] Are you looking at the right form/source?
  [ ] Is data restricted/blinded?
  [ ] Have you tried refreshing the listing?
"""
},

"video_tutorials": {
    "title": "CDB Video Tutorials",
    "keywords": ["video", "tutorial", "watch", "demo", "demonstration", "training", "how to video", "walkthrough", "screencast", "recording", "visual guide"],
    "content": """
CDB VIDEO TUTORIALS
=====================

Veeva provides video tutorials demonstrating key CDB Workbench features.
These are short, focused walkthroughs you can watch directly in your browser.

Note: Videos are hosted on the Veeva CDMS Help site and require
a supported browser with JavaScript enabled. No transcript is available
for these videos — watch them for step-by-step visual demonstrations.


FILTERS (7 videos)
-------------------
Learn how to use each filter operator in CDB listings:

  1. Filters: Null & Not Null
     Find rows with empty or non-empty values
     https://cdmshelp.veeva.com/gr/videos/cdb/filters-null-not-null/

  2. Filters: Equals & Does Not Equal
     Exact match or exclusion filtering
     https://cdmshelp.veeva.com/gr/videos/cdb/filters-equals-does-not-equal/

  3. Filters: Less Than & Greater Than
     Numeric and date comparison filters
     https://cdmshelp.veeva.com/gr/videos/cdb/filters-less-than-greater-than/

  4. Filters: Less Than or Equal To & Greater Than or Equal To
     Inclusive range boundary filters
     https://cdmshelp.veeva.com/gr/videos/cdb/filters-less-than-or-equal-to-greater-than-or-equal-to/

  5. Filters: In & Between
     Multi-value matching and range filters
     https://cdmshelp.veeva.com/gr/videos/cdb/filters-in-between/

  6. Filters: Contains & Does Not Contain
     Text substring search filters
     https://cdmshelp.veeva.com/gr/videos/cdb/filters-contains-does-not-contain/

  7. Filters: Starts With & Ends With
     Text prefix/suffix matching filters
     https://cdmshelp.veeva.com/gr/videos/cdb/filters-starts-with-ends-with/


REVIEW LISTINGS & DASHBOARD (5 videos)
----------------------------------------
Learn how to use review workflows and track progress:

  8. Review Dashboard Navigation
     Navigate the review dashboard, view progress, and manage review tasks
     https://cdmshelp.veeva.com/gr/videos/cdb/review-dashboard-navigation/

  9. Filtering Review Listings
     Apply filters within review listings to focus on specific data
     https://cdmshelp.veeva.com/gr/videos/cdb/filtering-review-listings/

  10. Review Listing Statuses
      Understand and manage row-level review statuses (Open, Complete, etc.)
      https://cdmshelp.veeva.com/gr/videos/cdb/review-listing-statuses/

  11. Review Progress Report
      Generate and schedule progress reports for review tracking
      https://cdmshelp.veeva.com/gr/videos/cdb/review-progress-report/

  12. Data Cleaning Paths
      Understand the data cleaning workflow from query to resolution
      https://cdmshelp.veeva.com/gr/videos/cdb/data-cleaning-paths/


QUERIES (3 videos)
-------------------
Learn how to manage queries efficiently:

  13. Closing Queries in Batches
      Close multiple queries at once to speed up data cleaning
      https://cdmshelp.veeva.com/gr/videos/cdb/closing-queries-in-batches/

  14. Applying Queries in Batches
      Apply (open) multiple queries simultaneously from listings
      https://cdmshelp.veeva.com/gr/videos/cdb/applying-queries-in-batches/

  15. Automate Queries with Checks
      Create automated checks that generate queries on matching data
      https://cdmshelp.veeva.com/gr/videos/cdb/automate-queries-with-checks/


LISTING BUILDER (4 videos)
----------------------------
Learn how to build and modify listings with the drag-and-drop builder:

  16. Listing Builder: Selecting Items and Properties
      Choose forms, items, and properties to include in your listing
      https://cdmshelp.veeva.com/gr/videos/cdb/listing-builder-selecting-items-and-properties/

  17. Listing Builder: Setting Listing Structure
      Configure the layout and structure of your custom listing
      https://cdmshelp.veeva.com/gr/videos/cdb/listing-builder-setting-listing-structure/

  18. Listing Builder: Modify Listings
      Edit existing listings by adding, removing, or reordering columns
      https://cdmshelp.veeva.com/gr/videos/cdb/listing-builder-modify-listings/

  19. Listing Builder: Validations
      Understand validation rules and resolve listing builder errors
      https://cdmshelp.veeva.com/gr/videos/cdb/listing-builder-validations/


RELATED VAULT EDC VIDEOS
--------------------------
These Vault EDC videos cover topics relevant to CDB users:

  Clinical Reporting (4 videos):
    - Clinical Reporting: Listing Builder
      https://cdmshelp.veeva.com/gr/videos/clinical-reporting/clinical-reporting-listing-builder/
    - Clinical Reporting: Navigation
      https://cdmshelp.veeva.com/gr/videos/clinical-reporting/clinical-reporting-navigation/
    - Clinical Reporting: Export
      https://cdmshelp.veeva.com/gr/videos/clinical-reporting/clinical-reporting-export/
    - Clinical Reporting: Import
      https://cdmshelp.veeva.com/gr/videos/clinical-reporting/clinical-reporting-import/

  Review & Protocol Deviations (4 videos):
    - Completing Source Data Verification (SDV)
      https://cdmshelp.veeva.com/gr/videos/review/completing-sdv/
    - Completing Data Management Review (DMR)
      https://cdmshelp.veeva.com/gr/videos/review/completing-dmr/
    - Creating Manual Protocol Deviations
      https://cdmshelp.veeva.com/gr/videos/review/creating-manual-protocol-deviations/
    - Reviewing Protocol Deviations
      https://cdmshelp.veeva.com/gr/videos/review/reviewing-protocol-deviations/

  Study Configuration & Admin (3 videos):
    - Edit Checks
      https://cdmshelp.veeva.com/gr/videos/study-configuration/edit-checks/
    - CRO Admin: Deploy from Template Vault
      https://cdmshelp.veeva.com/gr/videos/study-administration/deploy-from-template-vault/
    - Listings to Reports
      https://cdmshelp.veeva.com/gr/videos/study-administration/listings-to-reports/


ALL VEEVA CDMS VIDEOS:
  https://cdmshelp.veeva.com/gr/videos/
  (54 total videos covering Data Entry, Review, Labs, Study Config,
   Administration, Clinical Reporting, Training, Imaging, and CDB)
"""
},

}

# ============================================================================
# TOPIC INDEX - Menu number to knowledge base key
# ============================================================================

TOPIC_INDEX = {
    "1": "navigation",
    "2": "search_favorite",
    "3": "listings_overview",
    "4": "using_listings",
    "5": "sort_filter",
    "6": "actions_on_listings",
    "7": "custom_listings",
    "8": "listing_builder",
    "9": "queries",
    "10": "checks",
    "11": "views",
    "12": "review_listings",
    "13": "observations",
    "14": "protocol_deviations",
    "15": "importing_edc_data",
    "16": "importing_3pd",
    "17": "importing_reference_data",
    "18": "import_package_config",
    "19": "key_mapping",
    "20": "audit_log",
    "21": "import_errors",
    "22": "exports",
    "23": "export_audit_log",
    "24": "sff_api",
    "25": "deployments",
    "26": "cloning",
    "27": "clean_patient_tracker",
    "28": "review_dashboard",
    "29": "open_edc",
    "30": "unblinding_rules",
    "31": "configuring_core_listings",
    "32": "mask_blinded_data",
    "33": "source_users",
    "34": "source_notifications",
    "35": "export_notifications",
    "36": "cql_reference",
    "37": "administration",
    "38": "troubleshooting",
    "39": "video_tutorials",
}

TOPIC_MENU = """
==============================================================================
   CDB WORKBENCH ASSISTANT - TOPIC GUIDE
==============================================================================

  Pick a number, type a question, or PASTE a message you see in CDB.

  GETTING STARTED
    1.  Navigating CDB Workbench
    2.  Search & Favorite Listings

  LISTINGS
    3.  Listings Overview (types of listings)
    4.  Using Listings (opening, viewing, exporting)
    5.  Sort & Filter Listing Data
    6.  Performing Actions on Listings (queries, observations, PDs)
    7.  Creating Custom Listings
    8.  Using the Listing Builder

  DATA QUALITY
    9.  Querying Data (create, respond, close queries)
    10. Checks (automate queries & protocol deviations)
    11. Views (creating & browsing)
    12. Review Listings (data review workflow)
    13. Observations (collaborate before querying)
    14. Protocol Deviations

  DATA MANAGEMENT
    15. Importing Veeva EDC Data
    16. Importing 3rd Party Data (3PD)
    17. Importing Reference Data
    18. Import Package Configuration (Manifest Builder)
    19. Mapping Keys for Import
    20. Import Audit Log
    21. Data Import Errors & Warnings

  EXPORT & DEPLOYMENT
    22. Exporting Data (definitions, packages, scheduling)
    23. Export Audit Log
    24. Study File Format (SFF) API
    25. Managing Deployments
    26. Cloning Objects Between Studies

  MONITORING & ADMIN
    27. Clean Patient Tracker
    28. Review Dashboard
    29. OpenEDC: Third Party EDC Studies
    30. Unblinding Rules
    31. Configuring Core Data Listings
    32. Mask Blinded Data
    33. Managing Source User Access
    34. Source Notification Subscriptions
    35. Export Notification Subscriptions
    36. CQL Reference (Full)
    37. CDB Administration
    38. Troubleshooting
    39. CDB Video Tutorials

  COMMANDS
    menu  - Show this menu        help  - Usage tips
    quit  - Exit                  Any error code (P-001, D-003, etc.)

==============================================================================
"""

# ============================================================================
# CONTEXT & FOLLOW-UP
# ============================================================================

FOLLOW_UPS = {
    "navigation": ["Type '2' to learn about search & favorites", "Type '3' for listing types overview"],
    "search_favorite": ["Type '3' for listings overview", "Type '7' to create a custom listing"],
    "listings_overview": ["Type '4' to learn how to use listings", "Ask 'how do i create a custom listing'"],
    "using_listings": ["Type '5' for sort & filter details", "Type '6' for actions on listings"],
    "sort_filter": ["Ask 'how do i create a custom listing'", "Type '36' for CQL reference"],
    "actions_on_listings": ["Type '9' for query details", "Type '13' for observations"],
    "custom_listings": ["Type '8' for Listing Builder guide", "Type '36' for CQL reference"],
    "listing_builder": ["Type '7' for custom listings", "Type '10' for creating checks"],
    "queries": ["Type '10' to automate queries with Checks", "Type '13' to use Observations first"],
    "checks": ["Type '9' for query details", "Ask 'how do i deploy' to move checks to production"],
    "views": ["Ask 'how do i create a custom listing'", "Type '36' for CQL reference"],
    "review_listings": ["Type '9' for querying data", "Type '28' for Review Dashboard"],
    "observations": ["Type '9' for formal queries", "Type '14' for Protocol Deviations"],
    "protocol_deviations": ["Type '10' to automate PDs with Checks", "Type '9' for queries"],
    "importing_edc_data": ["Ask 'how to import 3pd' for third party data", "Type '21' for error codes"],
    "importing_3pd": ["Type '21' for import error codes", "Type '19' for key mapping"],
    "importing_reference_data": ["Type '19' for key mapping", "Type '21' for error codes"],
    "import_package_config": ["Type '16' for 3PD import process", "Type '21' for error codes"],
    "key_mapping": ["Type '16' for 3PD import process", "Type '21' for error codes"],
    "audit_log": ["Type '16' for 3PD import process", "Type '37' for administration"],
    "import_errors": ["Ask 'how to import 3pd' for the full process", "Type '19' for key mapping"],
    "exports": ["Type '24' for Study File Format API", "Type '25' for deployments"],
    "export_audit_log": ["Type '22' for exporting data", "Type '37' for administration"],
    "sff_api": ["Type '22' for standard exports", "Type '25' for deployments"],
    "deployments": ["Type '26' for cloning between studies", "Ask 'how do i create a check'"],
    "cloning": ["Type '25' for deployments", "Type '37' for administration"],
    "clean_patient_tracker": ["Type '28' for Review Dashboard", "Type '12' for review listings"],
    "review_dashboard": ["Type '12' for review listings", "Type '27' for Clean Patient Tracker"],
    "open_edc": ["Type '16' for importing 3PD", "Type '37' for administration"],
    "unblinding_rules": ["Type '32' for masking blinded data", "Type '16' for importing 3PD"],
    "configuring_core_listings": ["Type '3' for listings overview", "Type '37' for administration"],
    "mask_blinded_data": ["Type '30' for unblinding rules", "Type '37' for administration"],
    "source_users": ["Type '34' for source notifications", "Type '37' for administration"],
    "source_notifications": ["Type '35' for export notifications", "Type '37' for administration"],
    "export_notifications": ["Type '34' for source notifications", "Type '22' for exporting data"],
    "cql_reference": ["Ask 'cql examples' for a guided tutorial", "Ask 'how do i create a custom listing'"],
    "administration": ["Type '33' for source user access", "Type '34' for notifications"],
    "troubleshooting": ["Paste any error message for specific help", "Type '21' for error code reference"],
    "video_tutorials": ["Type '5' for Sort & Filter details", "Type '12' for Review Listings", "Type '8' for Listing Builder"],
}


# ============================================================================
# NEXT STEPS - Workflow-aware guidance for "what do I do next?" queries
# ============================================================================
# Each key maps to a structured response describing the logical next actions
# after viewing that topic. This provides process-aware guidance.

NEXT_STEPS = {
    "navigation": {
        "title": "After Getting Started - Your Next Steps",
        "content": """
WHAT TO DO NEXT AFTER GETTING ORIENTED
========================================

Now that you know how to navigate CDB Workbench, here is the typical workflow:

STEP 1: OPEN YOUR STUDY
  - From the Studies page, click on your study name
  - The Dashboard page opens showing review progress

STEP 2: REVIEW YOUR DATA
  - Go to Listings (via the Navigation Drawer)
  - Open Core Listings to see imported EDC data
  - Each form has an auto-generated Core Listing

STEP 3: START CLEANING DATA
  - Open a listing and review the data
  - Create queries on questionable data points (click a cell > Create Query)
  - Use Observations to collaborate before querying

STEP 4: CHECK YOUR PROGRESS
  - Review Dashboard shows overall cleaning progress
  - Clean Patient Tracker shows per-subject status

COMMON FIRST TASKS:
  - "How do I create a custom listing?" - build your own data view
  - "How do I import 3rd party data?" - bring in non-EDC data
  - "How do I create a check?" - automate query generation
""",
        "follow_ups": ["how do i create a custom listing", "how do i import 3rd party data"],
    },
    "search_favorite": {
        "title": "After Learning Search & Favorites - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you can search and favorite listings:

  1. SEARCH for the listings you use most often
  2. FAVORITE them for quick access from the star menu
  3. OPEN a listing and start reviewing data

IF YOU NEED A CUSTOM VIEW:
  - Create a Custom Listing with your own CQL query
  - Use the Listing Builder for drag-and-drop creation

IF YOU NEED TO CLEAN DATA:
  - Open a listing > click cells to query or observe
  - Use the Sort & Filter menu to focus on specific data
""",
        "follow_ups": ["how do i create a custom listing", "5"],
    },
    "listings_overview": {
        "title": "After Learning About Listing Types - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you understand the different listing types:

  1. Go to Listings in the Navigation Drawer
  2. Browse Core Listings - one exists per form, auto-generated
  3. Open a listing by clicking its title

TO CREATE YOUR OWN LISTING:
  1. Click "Create New" > "Listing" in the top navigation
  2. Choose Listing Builder (drag-and-drop) or CQL Editor
  3. Select forms and items to include
  4. Save as Public (shared) or Private (only you)

TO REVIEW DATA:
  - Enable "Review" on a listing to track review progress
  - Review Listings appear in the Review tab

KEY DECISION POINTS:
  - Need a quick view? Use Core Listings (already created)
  - Need custom columns? Create a Custom Listing
  - Need to track review? Enable Review on a listing
""",
        "follow_ups": ["how do i create a custom listing", "4"],
    },
    "using_listings": {
        "title": "After Learning to Use Listings - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you can open and navigate listings:

  1. SORT & FILTER your data to focus on what matters
     - Hover a column header > click the filter icon
     - Select sort order or add filter conditions

  2. TAKE ACTION on data issues:
     - Click a cell to open the Cell Details panel
     - Create a Query if data is questionable
     - Create an Observation for team discussion
     - Create a Protocol Deviation if protocol was violated

  3. EXPORT your data:
     - Listing menu > "Generate CSV" to download
     - Or add listings to an Export Definition for recurring exports

  4. CUSTOMIZE your view:
     - Pin columns to keep them visible while scrolling
     - Hide columns you don't need
     - Open the CQL Editor to modify the query

COMMON NEXT ACTIONS:
  - "How do I create a query?" - flag data issues
  - "How do I sort and filter?" - organize your view
  - "How do I export data?" - download or schedule exports
""",
        "follow_ups": ["how do i create a query", "5"],
    },
    "sort_filter": {
        "title": "After Learning Sort & Filter - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you can sort and filter listing data:

  1. APPLY FILTERS to focus on specific data:
     - Filter by site, subject, status, or any column
     - Use "Compare" to filter one column against another

  2. TAKE ACTION on the filtered results:
     - Create queries on questionable data
     - Set review statuses on filtered rows
     - Generate a CSV of filtered data

  3. FOR MORE ADVANCED FILTERING:
     - Open the CQL Editor (Actions menu > CQL Editor)
     - Add WHERE clauses directly in CQL
     - Use functions like CONTAINS, BETWEEN, IN()

  4. SAVE your filtered view:
     - Listing menu > "Save As" to create a custom listing
     - Your filters become part of the saved CQL

TIP: Filters ADD to the existing WHERE clause. To replace it
entirely, use the CQL Editor.
""",
        "follow_ups": ["36", "how do i create a custom listing"],
    },
    "actions_on_listings": {
        "title": "After Learning Listing Actions - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you know the available actions:

FOR DATA CLEANING:
  1. Open a listing with your study data
  2. Review data row by row
  3. Click cells to open the Cell Details panel
  4. Create queries on data that needs clarification
  5. Create observations for team discussion

FOR AUTOMATING QUERIES:
  1. Create a Check (automates query generation)
  2. Define the CQL criteria that identifies issues
  3. Set up an Automated Query Action
  4. Checks run hourly and on deployment

FOR PROTOCOL DEVIATIONS:
  1. Click a cell > Protocol Deviations tab > Create PD
  2. Fill in Summary, Category, Severity, Dates
  3. Or automate PD creation with Checks

TRACKING PROGRESS:
  - Review Dashboard shows query/review progress
  - Clean Patient Tracker shows per-subject cleanliness
""",
        "follow_ups": ["how do i create a check", "9"],
    },
    "custom_listings": {
        "title": "After Creating a Custom Listing - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you have a custom listing:

  1. REVIEW YOUR RESULTS
     - Check that the data looks correct
     - Sort and filter to verify all expected data is present

  2. MAKE IT REVIEW-ENABLED (optional)
     - Listing menu > Properties > Edit > Review: Enabled
     - This lets you track row-by-row review progress

  3. SHARE WITH YOUR TEAM
     - Set Listing Access to "Public" so others can see it
     - Or keep it "Private" for personal use

  4. ADD TO AN EXPORT DEFINITION
     - Go to Export > Definitions > Create
     - Add your listing to export as CSV or SAS

  5. DEPLOY TO PRODUCTION (if in TST)
     - Set status to "Ready for Approval" then "Approved"
     - Go to Deployments > select listing > Deploy

  6. COPY TO ANOTHER STUDY
     - Listing menu > "Copy to" > select target study

COMMON NEXT STEPS:
  - "How do I deploy?" - move listings to production
  - "How do I export data?" - create export packages
""",
        "follow_ups": ["how do i deploy to production", "how do i export data"],
    },
    "listing_builder": {
        "title": "After Using the Listing Builder - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After creating a listing/check/view with the Listing Builder:

  1. VALIDATE AND SAVE
     - Click "Validate and Save" to check for errors
     - Fix any validation warnings (shown as icons in the nav)
     - Enter Title, Category, and Description

  2. REVIEW THE RESULTS
     - Open your saved listing to verify the data
     - Use the CQL Editor to fine-tune if needed

  3. IF YOU NEED TO MODIFY:
     - Click "Modify" to reopen the Listing Builder
     - Note: Only Builder-created objects can use the Builder

  4. SHARE OR DEPLOY:
     - Set to Public for team access
     - Enable Review to track progress
     - Move through Draft > Ready > Approved > Deploy

TIP: You can also use "Save As" to create a Check or View
from any listing you created.
""",
        "follow_ups": ["7", "how do i deploy to production"],
    },
    "queries": {
        "title": "After Learning About Queries - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you understand the query workflow:

  1. OPEN A LISTING and start reviewing data
  2. CLICK a cell with questionable data
  3. Click "Create Query" in the Cell Details panel
  4. Choose query type:
     - Custom: type your own message
     - Confirm Value: standardized "please confirm" message
     - Listing Defined: pre-configured for the listing

  5. MONITOR RESPONSES
     - Go to Queries page to see all queries
     - Outstanding tab: Open and Answered queries
     - Closed tab: Resolved queries

  6. CLOSE QUERIES when resolved
     - Click the cell > Close in the query details
     - Or batch close: select rows > Queries > Close

TO AUTOMATE QUERY CREATION:
  - Create a Check with CQL criteria
  - Add an Automated Query Action
  - Checks run hourly and generate queries automatically

NEXT: Automate queries with Checks, or explore Observations
for informal team collaboration before formal querying.
""",
        "follow_ups": ["how do i create a check", "13"],
    },
    "checks": {
        "title": "After Creating a Check - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After creating a Check:

  1. ADD AN AUTOMATED QUERY ACTION
     - Open the Check > Actions menu > "Automated Query Action"
     - Select the Item or Event Date to query on
     - Enter the query message (use tokens for dynamic values)
     - Click Save - the check runs immediately

  2. MONITOR CHECK RESULTS
     - The Check runs hourly and on deployment
     - View the "Automated" tab on the Checks page
     - Click "Last Run" column to see run status
     - Click query links in the Query Action panel

  3. ADD A PROTOCOL DEVIATION ACTION (optional)
     - Actions menu > "PD Action"
     - Configure PD fields (Category, Severity, etc.)

  4. DEPLOY TO PRODUCTION
     - Set status: Draft > Ready for Approval > Approved
     - Go to Deployments > select > Deploy

  5. REVIEW ON THE DASHBOARD
     - The Review Dashboard shows Check Summary
     - See query/PD counts from automated checks

IMPORTANT: Saving changes to a Check returns it to Draft
status and re-runs it immediately.
""",
        "follow_ups": ["how do i deploy to production", "28"],
    },
    "views": {
        "title": "After Creating a View - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After creating a View:

  1. USE IT IN CUSTOM LISTINGS
     - Create a new listing and reference your View in CQL
     - Views simplify complex multi-form queries

  2. USE IT IN CHECKS
     - Listing menu > "Save As > Check"
     - Automate queries based on the View's data

  3. DEPLOY TO PRODUCTION
     - Views must be deployed separately from listings
     - Go to Deployments > Approved Views tab > Deploy

  4. SHARE WITH YOUR TEAM
     - Views are accessible to users with Browse View permission

NOTE: If you delete a View, any listings referencing it
become Invalid. Modify those listings first.
""",
        "follow_ups": ["how do i create a custom listing", "how do i deploy to production"],
    },
    "review_listings": {
        "title": "After Enabling Review - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you have a Review Listing:

  1. START REVIEWING DATA
     - Open the Review Listing from the Review tab
     - Click the Review column on a row
     - Select "Mark as In Progress" to begin

  2. SET REVIEW STATUS ON EACH ROW
     - "Mark as Reviewed" - data is clean
     - "Mark as Known Discrepancy" - known issue, no query needed
     - Use batch mode: select checkboxes > "Set Status"

  3. HANDLE DATA CHANGES
     - A delta icon appears when data changes after review
     - Click the delta to dismiss or re-review

  4. TRACK PROGRESS
     - Review Dashboard shows per-listing progress bars
     - Clean Patient Tracker shows per-subject status

  5. EXPORT REVIEW STATUS
     - Listing menu > "Generate CSV"
     - CSV includes: Reviewed By, Reviewed On, Review Status

IMPORTANT: Production Review Listings refresh every 60 minutes.
Non-production: click "Refresh" manually.
""",
        "follow_ups": ["28", "27"],
    },
    "observations": {
        "title": "After Learning About Observations - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Now that you understand Observations:

  1. OPEN A LISTING and click a cell
  2. Click "Create Observation" in the Observations tab
  3. Select category: Mismatch, Out of Range, or Unexpected
  4. Enter details and Save

  5. COLLABORATE WITH YOUR TEAM
     - Assign observations to specific users
     - Team members reply and update status (Open/Pending)

  6. DECIDE ON NEXT ACTION
     - If issue confirmed: Close observation and Create a Query
     - If resolved: Close the observation
     - If protocol violation: Create a Protocol Deviation

  7. BATCH OPERATIONS
     - Click "Observations" button > select category
     - Click multiple cells > Apply > enter details > Submit

WORKFLOW: Observations are informal (team discussion) before
formal Queries (sent to site). Use observations first when
unsure if a query is needed.
""",
        "follow_ups": ["9", "14"],
    },
    "protocol_deviations": {
        "title": "After Learning About Protocol Deviations - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After understanding Protocol Deviations:

  1. CREATE A PD ON A DATA POINT
     - Open a listing > click the relevant cell
     - Protocol Deviations tab > "Create PD"
     - Fill: Summary, Category, Severity, Dates > Submit

  2. AUTOMATE PD CREATION
     - Create a Check with CQL identifying deviations
     - Add a PD Action (Actions menu > "PD Action")
     - The check runs hourly and creates PDs automatically

  3. REVIEW PDs
     - Go to the Protocol Deviations listing
     - "All Protocol Deviations" shows all sources

  4. INACTIVATE IF NO LONGER APPLICABLE
     - Click "Inactivate" on a PD
     - Select reason: "Updated information" or "Self-evident correction"

  5. EXPORT PDs
     - Generate CSV from the PD listing
     - Or include in an Export Definition

NOTE: PDs created in Veeva EDC are automatically imported.
You can view but not edit EDC-created PDs in CDB.
""",
        "follow_ups": ["how do i create a check", "how do i export data"],
    },
    "importing_edc_data": {
        "title": "After EDC Data Import - Next Steps",
        "content": """
WHAT TO DO NEXT
================

EDC data imports automatically every 15 minutes. After import:

  1. CHECK IMPORT STATUS
     - Go to Import page for your study
     - Verify the EDC source shows "Complete" status
     - If errors: download the issue log

  2. REVIEW YOUR CORE LISTINGS
     - Go to Listings > Core tab
     - One listing per form is auto-created
     - Verify data appears correctly

  3. IMPORT THIRD-PARTY DATA (if needed)
     - Prepare CSV files and manifest.json
     - Upload via FTP or Package Loader
     - See topic "Importing 3rd Party Data"

  4. START DATA CLEANING
     - Open listings and create queries
     - Create Checks to automate query generation
     - Enable Review Listings to track progress

  5. SET UP EXPORTS
     - Create Export Definitions for recurring data delivery
     - Schedule exports or use the SFF API

DESIGN CHANGES: Loaded daily at 00:00 GMT. All incremental
refreshes pause until the latest design loads.
""",
        "follow_ups": ["how do i import 3rd party data", "how do i create a check"],
    },
    "importing_3pd": {
        "title": "After Importing 3rd Party Data - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After uploading your 3PD package:

  1. CHECK IMPORT STATUS
     - Go to Import page for your study
     - Find your Source in the list
     - Status should progress: Queued > In Progress > Complete

  2. IF STATUS IS "PAUSED"
     - A new source or config change requires approval
     - Click "View Package Details" > review Differences
     - Click "Approve Package" or "Reject Package"

  3. IF STATUS IS "ERROR"
     - Download the issue log from the Package menu
     - Check error codes (P-001, D-001, etc.)
     - Fix CSV/manifest issues and re-upload

  4. IF STATUS IS "COMPLETE (WITH WARNINGS)"
     - Download logs to review warnings
     - Warnings D-002, D-003, D-004 auto-reprocess in 24hrs

  5. VERIFY YOUR DATA
     - Go to Listings > Core tab
     - A Core Listing was created for each CSV file
     - Check that data appears correctly

  6. SET UP KEY MAPPINGS (if values don't match)
     - Import > Key Mappings
     - Map Study/Site/Subject/Event values

  7. NEXT: Start creating queries, checks, and exports
""",
        "follow_ups": ["21", "19"],
    },
    "importing_reference_data": {
        "title": "After Importing Reference Data - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After importing reference data:

  1. VERIFY THE IMPORT
     - Check status on the Import page (Complete)
     - Use CQL: SHOW REFERENCE to see your objects
     - Use CQL: DESCRIBE Reference <name> for structure

  2. QUERY REFERENCE DATA
     - SELECT * FROM Reference_Object_Name
     - Use KEYMATCH() to check key relationships

  3. USE IN LISTINGS
     - Join reference data with clinical data in CQL
     - Reference objects join as LEFT OUTER JOIN
     - Keys must match related Item data types

  4. INCLUDE IN EXPORTS
     - Add listings using reference data to Export Definitions

REMEMBER: Reference data has max 4 keys and 35 item columns.
Clinical data from related forms must exist in CDB first.
""",
        "follow_ups": ["36", "how do i export data"],
    },
    "import_package_config": {
        "title": "After Configuring Import Package - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After building your manifest in the CDB Manifest Builder:

  1. DOWNLOAD THE GENERATED PACKAGE
     - Click "Generate Manifest" on the Summary page
     - Save the ZIP file

  2. ADD YOUR DATA
     - If you created CSV templates: unzip and add data rows
     - Ensure column headers match exactly (case-sensitive)
     - Use only Hyphen-Minus characters, not Unicode hyphens

  3. CREATE THE FINAL ZIP PACKAGE
     - Place all CSV files and manifest.json at root level
     - No folders inside the ZIP
     - Name: StudyName_Source_datetime.zip

  4. UPLOAD TO CDB
     - FTP: Upload to /workbench/ directory
     - Or: Use the CDB Package Loader in Workbench

  5. MONITOR THE IMPORT
     - Check Import page for status
     - First import always pauses for approval
""",
        "follow_ups": ["how do i import 3rd party data", "21"],
    },
    "key_mapping": {
        "title": "After Setting Up Key Mappings - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After creating key mappings:

  1. VERIFY MAPPING STATUS
     - Check the Key Mapping page for "Complete" status
     - If "Error": review the error message and fix CSV

  2. APPLY TO EXISTING DATA
     - New mappings do NOT apply to already-imported data
     - Wait for automatic reprocessing (24 hours)
     - Or re-import the data package

  3. IMPORT/RE-IMPORT YOUR 3PD PACKAGE
     - Upload via FTP or Package Loader
     - The new mappings will apply to the fresh import

  4. VERIFY DATA IN LISTINGS
     - Open Core Listings for your source
     - Confirm values mapped correctly
""",
        "follow_ups": ["how do i import 3rd party data", "21"],
    },
    "audit_log": {
        "title": "After Viewing the Audit Log - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After reviewing the Import Audit Log:

  1. IF YOU FOUND ERRORS
     - Note the package name and error status
     - Download the issue log from the Packages page
     - Fix issues and re-import

  2. IF YOU NEED APPROVAL HISTORY
     - Switch to "Import Approvals" log type
     - Review approval/rejection decisions and reasons

  3. DOWNLOAD FOR REPORTING
     - Click Download to export as CSV
     - File: {Study_Name}-Ingestion_Audit_Trail-{DateTime}.csv

  4. RELATED TASKS
     - Check Export Audit Log for export events
     - Review Admin Logs for object summaries
""",
        "follow_ups": ["23", "37"],
    },
    "import_errors": {
        "title": "After Reviewing Import Errors - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After identifying your import errors:

  FOR PACKAGE ERRORS (P-series):
    1. Fix the manifest.json file
    2. Re-create the ZIP package
    3. Re-upload via FTP or Package Loader

  FOR FILE ERRORS (F-series):
    1. Fix CSV file names, headers, or structure
    2. Update manifest if needed
    3. Re-create and re-upload

  FOR DATA ERRORS (D-series):
    1. Fix values in your CSV data
    2. Or set up Key Mappings to map values
    3. Re-upload the package

  FOR REFERENCE ERRORS (R-series):
    1. Fix the reference_manifest.json
    2. Ensure keys match and data types align
    3. Re-upload

  AFTER FIXING AND RE-UPLOADING:
    - Monitor Import page for new status
    - Download logs again if still showing errors
    - Warnings D-002/D-003/D-004 auto-reprocess in 24hrs
""",
        "follow_ups": ["how do i import 3rd party data", "19"],
    },
    "exports": {
        "title": "After Learning About Exports - Next Steps",
        "content": """
WHAT TO DO NEXT
================

After understanding Export Definitions:

  1. CREATE AN EXPORT DEFINITION
     - Export > Definitions > "+ Create..."
     - Enter Title, select type (Custom or Raw)
     - Drag listings from Available to Selected
     - Save

  2. GENERATE A PACKAGE
     - From the Export menu, select "Generate Package"
     - Choose CSV or SAS format
     - Download when ready (available for 30 days)

  3. SCHEDULE RECURRING EXPORTS (optional)
     - Export Definition > Properties > Edit
     - Check "Schedule" > set Date, Time (UTC), Interval
     - Up to 5 schedules per definition

  4. SET UP FTP DELIVERY (optional)
     - Configure FTP in EDC Tools or System Tools
     - Enable Delivery in the schedule settings

  5. SYNC WITH PARENT LISTINGS
     - When parent listings change, Export Definitions flag as "Impacted"
     - Review changes and click "Sync with Parent"
""",
        "follow_ups": ["24", "25"],
    },
    "export_audit_log": {
        "title": "After Viewing Export Audit Log - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Download the log as CSV for reporting
  2. Switch between log types (Exports, Packages, Listings)
  3. Review if export schedules or deliveries need attention
  4. Check Export Definitions for impacted listings
""",
        "follow_ups": ["22", "37"],
    },
    "sff_api": {
        "title": "After Learning About SFF API - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. ENABLE SFF in Study Settings (Tools > EDC Tools > Study Settings)
  2. Wait for the first full package (published at 12:00 PM UTC)
  3. Download the full package and ingest into your system
  4. Set up incremental polling every 15 minutes
  5. Handle the Deletes file for removed records
  6. Monitor full_required flag for design changes

IMPLEMENTATION TIPS:
  - Use manifest.json as source of truth for schema
  - Process packages in created_date order
  - Treat changes as Upsert (update or insert)
  - Full packages available every 24hrs, incremental every 15min
""",
        "follow_ups": ["22", "25"],
    },
    "deployments": {
        "title": "After Learning About Deployments - Next Steps",
        "content": """
WHAT TO DO NEXT
================

To deploy your listings/checks/views to production:

  1. SET STATUS TO "READY FOR APPROVAL"
     - Open the listing/check/view
     - Status menu > "Ready for Approval" > Save

  2. GET APPROVAL
     - Status menu > "Approved" > Save
     - (No enforced order - recommended: Draft > Ready > Approved)

  3. DEPLOY
     - Go to Deployments (Navigation Drawer)
     - Select approved objects in "Approved Listings" or "Approved Views"
     - Click "Deploy" > confirm

  4. MONITOR
     - Check Deployments > Packages for status
     - Status: Queued > In Progress > Deployed (or Error)

  5. VERIFY IN PRODUCTION
     - Open the production study
     - Confirm listings/checks appear and work correctly

BEFORE DEPLOYING: Download object summary logs as backup.
For Review Listings: download CSV first (deploy resets reviews).
""",
        "follow_ups": ["26", "how do i create a check"],
    },
    "cloning": {
        "title": "After Learning About Cloning - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. ENABLE CLONING in the source study (Admin > Set Clone Property)
  2. In the target study: Tools > Clone Packages > "Clone from Study"
  3. Select source study and drag objects to clone
  4. Click Submit to validate compatibility
  5. Review the package and resolve duplicates
  6. Click "Import Clone"
  7. Imported objects start in Draft status - proceed through approval

REMEMBER: Cloning only works between TST (test) studies.
""",
        "follow_ups": ["25", "37"],
    },
    "clean_patient_tracker": {
        "title": "After Viewing Clean Patient Tracker - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Based on the Clean Patient Tracker data:

  FOR SUBJECTS WITH OPEN QUERIES:
    - Click the count to view the query list
    - Answer or close queries as appropriate

  FOR INCOMPLETE REVIEWS:
    - Click the count to go to Review Dashboard
    - Open review listings and complete the review

  FOR INCOMPLETE SDV:
    - Complete Source Data Verification in EDC

  FOR UNCODED TERMS:
    - Complete coding in Veeva Coder

  FOR SUBJECTS NOT CLEAN:
    - Filter to "False" in the Clean column
    - Address all open items per subject
    - A subject is "Clean" when all queries closed, checks pass,
      reviews complete, SDV done, and terms coded

REPORTS:
  - Download Subject Report from Subjects menu
  - Generate Form and Event Reports (hourly, max 1/hr)
""",
        "follow_ups": ["28", "9"],
    },
    "review_dashboard": {
        "title": "After Viewing Review Dashboard - Next Steps",
        "content": """
WHAT TO DO NEXT
================

Based on your Review Dashboard:

  FOR LISTINGS NOT STARTED:
    - Click the listing name to open it
    - Start reviewing rows (Mark as In Progress > Reviewed)

  FOR LISTINGS WITH CHANGES:
    - Open the listing and look for delta icons
    - Dismiss changes or re-review affected rows

  FOR LISTINGS WITH OPEN QUERIES:
    - Click the query count link
    - Review and close queries

  FOR LOW COMPLETION:
    - Focus on listings with the lowest Reviewed percentage
    - Use batch mode to review multiple rows at once

DOWNLOADS:
  - Progress Report: full per-listing breakdown
  - Object Summary: all listings and views metadata
  - Deletion Log: audit trail of deleted objects
""",
        "follow_ups": ["12", "27"],
    },
    "open_edc": {
        "title": "After Learning About OpenEDC - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Contact your Veeva representative to enable OpenEDC
  2. Create a Study in EDC with "External" study type
  3. Set up users in Clinical Data for CDB access
  4. Prepare your import package with primary_source: true
  5. Upload and verify data in Core Listings

REMEMBER: OpenEDC does not support Key Mappings, Protocol
Deviations, Clean Patient Tracker, or the SFF API.
""",
        "follow_ups": ["how do i import 3rd party data", "37"],
    },
    "unblinding_rules": {
        "title": "After Setting Up Unblinding Rules - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Rules only apply to FUTURE imports (not existing data)
  2. Re-import or wait for reprocessing to apply new rules
  3. Verify unblinded data appears correctly in listings
  4. Test with different user roles to confirm access

TIP: Rules use AND within groups, OR between groups.
Max 6 groups per rule.
""",
        "follow_ups": ["32", "how do i import 3rd party data"],
    },
    "configuring_core_listings": {
        "title": "After Configuring Core Listings - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Mark configuration as "Ready" (Status menu)
  2. Get approval and "Apply" the configuration
  3. All Core Listings will reflect your chosen settings
  4. Verify by opening a Core Listing

RESET: Use "Reset Configurations" to return to defaults.
Download the Configuration Log for audit trail.
""",
        "follow_ups": ["3", "37"],
    },
    "mask_blinded_data": {
        "title": "After Configuring Blinded Data Masking - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Choose masking scope: Globally, UI Only, or Exports Only
  2. Save the configuration
  3. Set up Unblinding Rules if conditional unblinding is needed
  4. Verify masked items show "BLINDED" for users without access

WARNING: Masking selections reset when the feature is disabled.
""",
        "follow_ups": ["30", "37"],
    },
    "source_users": {
        "title": "After Managing Source Users - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Assign Sources and Listing Types to each Data Provider
  2. Data Providers can now answer 3PD queries on assigned sources
  3. Download the User Report for documentation
  4. Set up Source Notifications for import alerts
""",
        "follow_ups": ["34", "37"],
    },
    "source_notifications": {
        "title": "After Setting Up Notifications - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Add subscribers per source (max 20 per source)
  2. Configure Import Status and Change Approval notification types
  3. Set up Export Notifications for export events
  4. Users will receive emails on import success/failure
""",
        "follow_ups": ["35", "37"],
    },
    "export_notifications": {
        "title": "After Setting Up Export Notifications - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. Add subscribers for each status (Complete, Error, Delivered, Failed)
  2. Max 20 users per status
  3. Users receive email alerts on package events
  4. Check export schedules and FTP delivery settings
""",
        "follow_ups": ["22", "34"],
    },
    "cql_reference": {
        "title": "After Reading the CQL Reference - Next Steps",
        "content": """
WHAT TO DO NEXT
================

PUT CQL INTO PRACTICE:

  1. OPEN A CORE LISTING
     - Actions menu > "CQL Editor"
     - View the auto-generated CQL

  2. TRY SIMPLE MODIFICATIONS
     - Add a WHERE clause to filter data
     - Add ORDER BY to sort results
     - Use aliases (AS) to rename columns

  3. CREATE A CUSTOM LISTING
     - Start from a Core Listing
     - Modify the CQL in the editor
     - "Save As" to create your own listing

  4. TRY USEFUL FUNCTIONS
     - DATEDIFF(date1, date2) for day calculations
     - IF(condition, true, false) for conditional columns
     - COUNT() with GROUP BY for summaries

EXPLORE YOUR STUDY:
  - SHOW FORMS - see all available forms
  - DESCRIBE FORM <name> - see all items in a form
  - SHOW CODELIST <item> - see codelist options
""",
        "follow_ups": ["how do i create a custom listing", "how do i create a check"],
    },
    "administration": {
        "title": "After Reviewing Administration - Next Steps",
        "content": """
WHAT TO DO NEXT
================

COMMON ADMIN TASKS:
  1. Set up Source User access (Admin > Users)
  2. Configure Source Notifications (Admin > Source Notifications)
  3. Configure Export Notifications (Admin > Export Notifications)
  4. Schedule Progress Reports (Admin menu)
  5. Download Object Summary or Deletion Log (Admin menu)
  6. Enable Cloning (Admin > Set Clone Property)

FOR VAULT-LEVEL CONFIGURATION:
  - Configure Core Listings (Configurations area)
  - Enable Mask Blinded Data (Configurations area)
""",
        "follow_ups": ["33", "34"],
    },
    "troubleshooting": {
        "title": "Troubleshooting - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. PASTE the exact error message you see in CDB
     - I can match specific UI messages to resolutions

  2. TYPE an error code (e.g., P-001, D-003, F-005)
     - I have the full error reference with resolutions

  3. DESCRIBE your situation:
     - "my listing shows no data"
     - "this source has changes that requires an approval"
     - "import failed"

  4. CHECK COMMON ISSUES:
     - Permissions: ask your admin about your Study Role
     - Import errors: download the issue log
     - Listing errors: check CQL syntax in the editor
     - Export errors: check the Export Audit Log
""",
        "follow_ups": ["21", "38"],
    },
    "video_tutorials": {
        "title": "After Watching Video Tutorials - Next Steps",
        "content": """
WHAT TO DO NEXT
================

  1. TRY THE FEATURE IN YOUR STUDY
     - Open your CDB study and practice the workflow you just watched
     - Start with a non-production environment if available

  2. EXPLORE RELATED TOPICS
     - Type '5' for detailed Sort & Filter reference
     - Type '12' for Review Listings workflow
     - Type '8' for Listing Builder guide
     - Type '9' for Queries guide

  3. BROWSE ALL VIDEOS
     - Visit https://cdmshelp.veeva.com/gr/videos/ for the full library
     - 19 CDB-specific videos + 35 Vault EDC videos available
""",
        "follow_ups": ["5", "12", "8"],
    },
}
