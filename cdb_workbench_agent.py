#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Run with: python -X utf8 cdb_workbench_agent.py
"""
CDB Workbench Assistant Agent v2.0
====================================
An interactive assistant for Veeva CDB (Clinical Database) Workbench processes.
Built for CDB Reports Programmers with comprehensive step-by-step guidance.

Features:
  - Scenario-based matching: paste a UI message and get exact resolution steps
  - Natural language questions: ask anything in plain English
  - Topic browsing: type a number to jump to any topic
  - Contextual follow-ups: "What's Next?" guides you to the logical next step

Source: https://cdmshelp.veeva.com/gr/monitors/cdb/
"""

import re
import sys
import os
from difflib import SequenceMatcher
from cdb_knowledge_data import KNOWLEDGE_BASE, TOPIC_INDEX, TOPIC_MENU, FOLLOW_UPS

# Ensure UTF-8 output on Windows
if sys.platform == "win32":
    os.system("")  # Enable VT100 sequences
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")

# ============================================================================
# SCENARIOS - Specific UI messages, error messages, and real-world situations
# ============================================================================
# Each scenario maps a message or situation the user sees in CDB to an exact
# step-by-step resolution. This is the FIRST thing searched so specific
# situations always get specific answers.

SCENARIOS = [

# ── IMPORT APPROVAL SCENARIOS ──────────────────────────────────────────────
{
    "triggers": [
        "this source has changes that requires an approval",
        "this source has changes that require an approval",
        "source has changes",
        "requires an approval",
        "require an approval",
        "changes that require approval",
        "pending approval",
        "pending approvals",
        "package paused",
        "import paused",
        "paused status",
        "approve import",
        "approve package",
        "reject package",
        "approval needed",
        "configuration change",
        "config change detected",
    ],
    "title": "RESOLVING: \"This source has changes that requires an approval\"",
    "content": """
RESOLVING: "This source has changes that requires an approval"
================================================================

WHAT THIS MEANS:
  Your 3rd party data (3PD) import package contains configuration changes
  compared to the last successfully imported package for this Source.
  CDB has PAUSED the import and is waiting for you to review the changes
  and either Approve or Reject the package before it will continue.

  Common configuration changes that trigger this:
    - New columns added to a CSV file
    - Columns removed from a CSV file
    - Data type changes in the manifest (e.g., text -> integer)
    - New forms added to the package
    - Changes to item definitions (label, type, precision, etc.)
    - Changes to codelist definitions
    - Changes to column mappings (study, site, subject, event)

WHO CAN APPROVE:
  You need one of these roles:
    - CDMS Super User
    - CDMS Lead Data Manager
  Or a custom role with the "Approve Import" functional permission.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP: HOW TO APPROVE OR REJECT THE PACKAGE
══════════════════════════════════════════════════════════════════════════════

  Step 1:  In Workbench, navigate to your Study.

  Step 2:  Click "Import" in the Navigation Drawer (left-side menu)
           or from the Study menu.

  Step 3:  On the Import page, locate the Source that has the pending
           approval. You should see a notification or indicator showing
           the source has pending changes.

  Step 4:  Click "Packages" next to that Source to see the list of
           import packages.

  Step 5:  Filter the packages by clicking "Pending Approvals" to show
           only packages waiting for your decision.

  Step 6:  Find the paused package. It will have a status of "Paused".
           Click the Package menu (three-dot icon or arrow) next to it.

  Step 7:  Select "View Package Details" from the menu.

  Step 8:  In the Package Details dialog, click the "Differences" tab.
           This tab shows you EXACTLY what changed between this package
           and the last successfully imported package:
             - Added columns (highlighted in green)
             - Removed columns (highlighted in red)
             - Changed data types or configurations
             - New or modified forms

  Step 9:  REVIEW THE CHANGES CAREFULLY.
           Ask yourself:
             - Are these changes expected? (e.g., vendor updated their data)
             - Will these changes break any existing listings or checks?
             - Do the data types look correct?

  Step 10: Make your decision:

           TO APPROVE:
             a. Click the "Approve Package" button
             b. (Optional) Enter a reason for approval in the text box
                Example: "New lab columns added per vendor spec v2.1"
             c. Click "Approve" to confirm
             d. The package status will change to "Approved" and CDB
                will begin importing the data automatically.

           TO REJECT:
             a. Click the "Reject Package" button
             b. (Optional) Enter a reason for rejection in the text box
                Example: "Unexpected column removal - checking with vendor"
             c. Click "Reject" to confirm
             d. The package status will change to "Rejected" and the
                data will NOT be imported.

  Step 11: After approving, monitor the import status:
           Go back to Import > Packages for the Source.
           Watch for the status to progress:
             Approved -> In Progress -> Complete (or Complete with warnings)

══════════════════════════════════════════════════════════════════════════════
WHAT TO DO IF...
══════════════════════════════════════════════════════════════════════════════

  IF YOU DON'T HAVE PERMISSION TO APPROVE:
    Contact your CDMS Lead Data Manager or Super User and ask them
    to review and approve/reject the package. Tell them:
      - The Study name
      - The Source name
      - What package is paused

  IF YOU APPROVED BUT THE IMPORT STILL FAILS:
    Step 1: Go to Import > Packages > find the package
    Step 2: Click the Package menu > "Download Logs"
    Step 3: Open the Issue Log to see specific error codes
    Step 4: Type "17" or "import errors" in this assistant for
            the full error code reference

  IF YOU'RE NOT SURE WHETHER TO APPROVE:
    Step 1: Click "View Package Details" > "Differences" tab
    Step 2: Download the import package to inspect the CSV files
            (Import > Packages > click the Package link)
    Step 3: Compare against your expected data specification
    Step 4: Contact the data vendor if changes are unexpected

  IF MULTIPLE PACKAGES ARE PAUSED:
    Approve or reject them one at a time, starting with the oldest.
    CDB will process them in order. If you approve a newer package
    while an older one is still paused, the older package may be
    marked as "Skipped" or "Not Imported".

══════════════════════════════════════════════════════════════════════════════
VIEWING THE APPROVAL AUDIT LOG
══════════════════════════════════════════════════════════════════════════════
  To see a history of all approvals and rejections:
    Step 1: Navigate to Import for your Study
    Step 2: Click "Audit Log"
    Step 3: In the dropdown, select "Import Approvals Log"
    Step 4: Filter by Source and/or Date Range
    Step 5: Click "Apply"
    The log shows: Study, Source, Package, Uploaded Date, Uploaded By,
                   Decision, Decision By, Decision Date, Reason
"""
},

{
    "triggers": [
        "import status",
        "what does queued mean",
        "what does paused mean",
        "what does skipped mean",
        "what does not imported mean",
        "in progress status",
        "import complete",
        "import error status",
        "reprocess",
        "reprocess in progress",
    ],
    "title": "Understanding Import Statuses",
    "content": """
UNDERSTANDING IMPORT STATUSES
================================

When you import a package, it moves through different statuses.
Here is what each one means and what to do:

  STATUS                       | WHAT IT MEANS                      | WHAT TO DO
  ─────────────────────────────────────────────────────────────────────────────────
  Queued                       | Waiting in the processing queue     | Wait - it will process soon
  Paused                       | Config change detected              | You MUST approve or reject (see below)
  Approved                     | You approved it, import starting    | Wait for it to complete
  Rejected                     | You rejected the config changes     | Fix the package and re-upload
  Skipped                      | A newer package was processed first | Usually OK - the newer data is used
  In Progress                  | Import is actively running          | Wait for completion
  In Progress (with warnings)  | Running but some warnings found     | Wait, then check warnings
  Error                        | Import FAILED                       | Download logs to diagnose (see below)
  Complete                     | Successfully imported!              | You're good - check your listings
  Complete (with warnings)     | Imported but some data was skipped  | Download logs to check what was skipped
  Not Imported                 | Replaced by a newer package         | Usually OK - newer data was used instead
  Reprocess in Progress        | Auto-reprocessing underway          | Wait (runs 24h after initial import)
  Reprocessed Complete         | Reprocessing finished successfully  | Check your listings
  Reprocessed Error            | Reprocessing failed                 | Download logs to diagnose

──────────────────────────────────────────────────────────────────────────────
IF YOUR IMPORT IS "PAUSED":
──────────────────────────────────────────────────────────────────────────────
  This means CDB detected configuration changes in your package.
  Type "this source has changes that requires an approval" for
  detailed step-by-step instructions on how to approve/reject.

──────────────────────────────────────────────────────────────────────────────
IF YOUR IMPORT SHOWS "ERROR":
──────────────────────────────────────────────────────────────────────────────
  Step 1: Navigate to Import > find your Source > click "Packages"
  Step 2: Find the failed package
  Step 3: Click the Package menu (arrow icon)
  Step 4: Select "Download Logs"
  Step 5: Open the Issue Log CSV file
  Step 6: Look at the error codes (e.g., P-001, F-001, D-003)
  Step 7: Type the error code into this assistant for resolution steps

──────────────────────────────────────────────────────────────────────────────
IF YOUR IMPORT SHOWS "COMPLETE (WITH WARNINGS)":
──────────────────────────────────────────────────────────────────────────────
  Step 1: Navigate to Import > Source > Packages
  Step 2: Click the Package menu > "View Package Details"
  Step 3: Click the "Issues" tab
  Step 4: Review warning codes (D-010, D-012, D-015, etc.)
  Step 5: Warnings mean some data rows/values were SKIPPED
  Step 6: Download the Issue Log for full details
  Step 7: Fix the data and re-upload if needed

──────────────────────────────────────────────────────────────────────────────
AUTOMATIC REPROCESSING:
──────────────────────────────────────────────────────────────────────────────
  CDB automatically retries packages 24 hours after import if
  the ONLY warnings were:
    D-002: Site not found
    D-003: Subject not found
    D-004: Event not found
  This gives time for sites/subjects/events to be created.
  Only works in PRODUCTION environments (not TST/TRN/VAL).
"""
},

{
    "triggers": [
        "listing shows no data",
        "listing is empty",
        "no data in listing",
        "listing has no rows",
        "blank listing",
        "empty listing",
        "can't see data",
        "data not showing",
        "data missing from listing",
        "where is my data",
        "imported but no data",
    ],
    "title": "RESOLVING: Listing Shows No Data / Empty Listing",
    "content": """
RESOLVING: LISTING SHOWS NO DATA / EMPTY LISTING
====================================================

If your listing appears empty or shows no rows, follow these steps
in order. Check each one before moving to the next:

══════════════════════════════════════════════════════════════════════════════
CHECK 1: HAS THE DATA BEEN IMPORTED SUCCESSFULLY?
══════════════════════════════════════════════════════════════════════════════
  Step 1: Click "Import" in the Navigation Drawer
  Step 2: Find your Source in the list
  Step 3: Click "Packages"
  Step 4: Check the latest package status:
          - If "Complete" -> Data is imported, move to Check 2
          - If "Error" -> Import failed, fix errors and re-upload
          - If "Paused" -> Needs approval (type "requires approval" for help)
          - If "Queued" or "In Progress" -> Wait for it to finish
          - If "Complete (with warnings)" -> Some data was skipped,
            check the Issue Log

══════════════════════════════════════════════════════════════════════════════
CHECK 2: IS THE CQL FILTERING OUT ALL YOUR DATA?
══════════════════════════════════════════════════════════════════════════════
  Step 1: Open the listing
  Step 2: Click "CQL Editor" from the Actions menu
  Step 3: Look at the WHERE clause - is it too restrictive?
          Common issues:
            - WHERE @Form.Status = 'submitted__v'
              (only shows submitted forms - if all forms are blank
               or in_progress, nothing will show)
            - WHERE @HDR.Event.Status NOT IN ('did_not_occur__v')
              (correct, but check if all events are "Did Not Occur")
  Step 4: Try temporarily removing the WHERE clause and clicking "Apply"
  Step 5: If data appears, your filter was too restrictive. Adjust it.
  Step 6: If still empty, move to Check 3

══════════════════════════════════════════════════════════════════════════════
CHECK 3: ARE YOU LOOKING AT THE RIGHT FORM/SOURCE?
══════════════════════════════════════════════════════════════════════════════
  Step 1: Check the CQL FROM clause - is it referencing the correct form?
          Example: FROM labs.Chemistry  vs  FROM edc.Chemistry
  Step 2: For 3PD data, the format is: FROM source_name.form_name
  Step 3: Use CQL "SHOW FORMS" to see all available forms
  Step 4: Verify the form name matches exactly (case-sensitive for 3PD)

══════════════════════════════════════════════════════════════════════════════
CHECK 4: DO YOU HAVE PERMISSION TO SEE THIS DATA?
══════════════════════════════════════════════════════════════════════════════
  - If the data is RESTRICTED (blinded), you need "Restricted Data Access"
  - Blinded users see: restricted Items excluded, restricted rows excluded,
    restricted sources show no items at all
  - Ask your Lead Data Manager if the source/form is restricted

══════════════════════════════════════════════════════════════════════════════
CHECK 5: FOR NEWLY IMPORTED 3PD DATA - REFRESH THE VIEW
══════════════════════════════════════════════════════════════════════════════
  Step 1: New Core Listings from 3PD may not appear immediately
  Step 2: Open any OTHER existing Core Listing first
  Step 3: Navigate back to the Listings page
  Step 4: Your new listing should now appear
  Step 5: If using a non-production study, click the "Refresh" button

══════════════════════════════════════════════════════════════════════════════
CHECK 6: VERIFY THE DATA IN THE SOURCE FILE
══════════════════════════════════════════════════════════════════════════════
  Step 1: Download the import package:
          Import > Source > Packages > click the Package link
  Step 2: Extract the ZIP and open the CSV file
  Step 3: Verify the CSV actually contains data rows (not just headers)
  Step 4: Verify column names match what CQL expects
"""
},

{
    "triggers": [
        "listing invalid",
        "listing shows invalid",
        "invalid listing",
        "invalid status",
        "cql error",
        "cql syntax error",
        "syntax error in listing",
        "listing error",
        "listing not working",
    ],
    "title": "RESOLVING: Invalid Listing / CQL Syntax Error",
    "content": """
RESOLVING: INVALID LISTING / CQL SYNTAX ERROR
=================================================

An "Invalid" listing means the CQL statement has an error. This can happen
after study design changes, when a referenced View is deleted, or from
a typo in the CQL.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Open the invalid listing by clicking its Title.

  Step 2: Click "CQL Editor" from the Actions menu.
          The editor should show a red notification banner with
          the specific error message.

  Step 3: Read the error message carefully. Common errors:

          "Form not found: XYZ"
            -> The form name changed or was removed in a study design update
            -> Fix: Use SHOW FORMS to find the correct form name
            -> Update the FROM clause with the correct name

          "Item not found: ABC"
            -> An item was renamed or removed
            -> Fix: Use DESCRIBE FORM <form_name> to see current items
            -> Update the SELECT clause with the correct item name

          "View not found: MyView"
            -> The referenced View was deleted
            -> Fix: Recreate the View or update the CQL to reference
               a different View or use the form directly

          "Unexpected token..." or "Syntax error..."
            -> There's a typo in the CQL
            -> Fix: Check for missing commas, unmatched quotes,
               misspelled keywords (SELECT, FROM, WHERE)

          "Duplicate alias: ColumnName"
            -> Two columns have the same alias
            -> Fix: Give each column a unique alias using AS

  Step 4: Fix the CQL statement in the editor.

  Step 5: Click "Apply" to test your fix.
          - If the data appears, your fix worked!
          - If you see another error, repeat from Step 3.

  Step 6: Once working, click "Save" from the Listing menu
          to save your changes.

  NOTE: If you can't figure out the CQL issue, click "Reset" in the
  CQL Editor to go back to the last saved version, then try a different
  approach.

  TIP: Use these CQL commands to explore your study structure:
    SHOW FORMS              -> See all available form names
    DESCRIBE FORM <name>    -> See all items in a form
    SHOW EVENTS             -> See all events
    SHOW VIEWS              -> See all views
    SHOW CODELIST <item>    -> See codelist values for an item
"""
},

{
    "triggers": [
        "can't create query",
        "cannot create query",
        "unable to create query",
        "create query greyed out",
        "create query grayed out",
        "no create query option",
        "open query permission",
        "can't open query",
    ],
    "title": "RESOLVING: Cannot Create a Query",
    "content": """
RESOLVING: CANNOT CREATE A QUERY
====================================

If you can't create queries, follow these checks:

══════════════════════════════════════════════════════════════════════════════
CHECK 1: DO YOU HAVE THE REQUIRED PERMISSION?
══════════════════════════════════════════════════════════════════════════════
  You need the "Open Query" functional permission to create queries.
  This is included by default in these standard roles:
    - CDMS Lead Data Manager
    - CDMS Data Manager

  If you don't have this permission:
    Step 1: Contact your Study Administrator or User Administrator
    Step 2: Ask them to assign you a role with "Open Query" permission
    Step 3: Once assigned, log out and back in for changes to take effect

══════════════════════════════════════════════════════════════════════════════
CHECK 2: ARE YOU CLICKING THE RIGHT PLACE?
══════════════════════════════════════════════════════════════════════════════
  To create a query on a data point:
    Step 1: Open a data listing (Core, Custom, or Review listing)
    Step 2: Click directly on a DATA CELL (not the header)
    Step 3: The Cell Details panel opens on the right side
    Step 4: Look for the "Create Query" button in the panel
    Step 5: If you don't see it, you may be clicking on a
            non-queryable cell (like a header property)

══════════════════════════════════════════════════════════════════════════════
CHECK 3: IS THIS A 3PD SOURCE WITH RESTRICTED ACCESS?
══════════════════════════════════════════════════════════════════════════════
  If the listing shows 3rd party data, check if you have access:
    Step 1: Go to Admin > Users
    Step 2: Check if your user has "Source Access" for this source
    Step 3: If not, ask your Lead DM to grant you access

══════════════════════════════════════════════════════════════════════════════
CHECK 4: DOES THE CELL ALREADY HAVE AN OPEN QUERY?
══════════════════════════════════════════════════════════════════════════════
  Some cells may already have an open query. In that case, you would
  Reply to the existing query instead of creating a new one.
  Look for the query indicator (highlighted cell) before trying to create.
"""
},

{
    "triggers": [
        "can't close query",
        "cannot close query",
        "unable to close query",
        "close query greyed out",
        "close query grayed out",
        "close query permission",
        "no close option",
    ],
    "title": "RESOLVING: Cannot Close a Query",
    "content": """
RESOLVING: CANNOT CLOSE A QUERY
====================================

If you can't close queries, follow these checks:

══════════════════════════════════════════════════════════════════════════════
CHECK 1: DO YOU HAVE THE "CLOSE QUERY" PERMISSION?
══════════════════════════════════════════════════════════════════════════════
  You need the "Close Query" functional permission.
  This is included by default in:
    - CDMS Lead Data Manager
    - CDMS Data Manager (may vary by configuration)

  If you only have "Answer Query" permission, you can reply to queries
  but NOT close them. Ask your administrator for the Close Query permission.

══════════════════════════════════════════════════════════════════════════════
CHECK 2: HOW TO CLOSE A SINGLE QUERY
══════════════════════════════════════════════════════════════════════════════
  Method A (From Query Listing):
    Step 1: Go to Queries page via Navigation Drawer
    Step 2: Open the Outstanding Queries listing
    Step 3: Click the query row to open the Query Details panel
    Step 4: (Optional) Type a closing comment
    Step 5: Click the "Close" button

  Method B (From Cell Details in a Data Listing):
    Step 1: Open a data listing
    Step 2: Click the cell that has the query (highlighted cell)
    Step 3: The Cell Details panel shows the query
    Step 4: (Optional) Type a comment
    Step 5: Click "Close"

══════════════════════════════════════════════════════════════════════════════
CHECK 3: HOW TO CLOSE MULTIPLE QUERIES AT ONCE (BATCH)
══════════════════════════════════════════════════════════════════════════════
  From a Query Listing:
    Step 1: Select the checkboxes on the rows you want to close
    Step 2: Click the "Close Query" button in the toolbar
    Step 3: (Optional) Enter a comment
    Step 4: Click "Save"

  From a Data Listing:
    Step 1: Select the row checkboxes
    Step 2: Click the "Close Query" button
    Step 3: Select whether to close on "Event Date" or "Item"
    Step 4: (Optional) Enter a message
    Step 5: Click "Close"
"""
},

{
    "triggers": [
        "manifest file could not be read",
        "p-001",
        "manifest error",
        "manifest syntax",
        "json error",
        "json syntax error",
        "bad manifest",
        "invalid manifest",
        "manifest.json error",
    ],
    "title": "RESOLVING: P-001 - Manifest File Could Not Be Read",
    "content": """
RESOLVING: P-001 - MANIFEST FILE COULD NOT BE READ
=====================================================

This error means CDB cannot parse your manifest.json file. The JSON
structure has a syntax error.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Extract your ZIP package and open manifest.json in a text editor.

  Step 2: Check for these COMMON JSON MISTAKES:

          MISSING COMMAS between objects:
            WRONG:  {"filename": "ae.csv" "study": "Study"}
            RIGHT:  {"filename": "ae.csv", "study": "Study"}

          TRAILING COMMA after last item:
            WRONG:  {"study": "MyStudy", "source": "Labs",}
            RIGHT:  {"study": "MyStudy", "source": "Labs"}

          MISSING QUOTES around strings:
            WRONG:  {study: MyStudy}
            RIGHT:  {"study": "MyStudy"}

          WRONG QUOTE CHARACTERS (curly/smart quotes):
            WRONG:  {"study": "MyStudy"}  (smart quotes from Word/Outlook)
            RIGHT:  {"study": "MyStudy"}  (straight quotes)

          UNESCAPED SPECIAL CHARACTERS:
            WRONG:  {"label": "Patient's Weight"}
            RIGHT:  {"label": "Patient\\'s Weight"}

          MISMATCHED BRACKETS:
            Make sure every { has a matching }
            Make sure every [ has a matching ]

  Step 3: Validate your JSON using a free online validator:
          Search for "JSON validator" in your browser, paste your
          manifest content, and it will highlight exactly where
          the syntax error is.

  Step 4: Make sure the file is saved as EXACTLY "manifest.json"
          (lowercase, case-sensitive).

  Step 5: Make sure the file is saved with UTF-8 encoding
          (not UTF-8 with BOM).

  Step 6: Re-create the ZIP with the fixed manifest.json and
          all CSV files at the SAME LEVEL (not inside a folder).

  Step 7: Re-upload the package via FTP or Package Loader.

══════════════════════════════════════════════════════════════════════════════
ALTERNATIVE: USE THE CDB MANIFEST BUILDER TOOL
══════════════════════════════════════════════════════════════════════════════
  Instead of writing JSON by hand, use Veeva's visual Manifest Builder:
    General Release:  https://cdb-1-wkb-ipb.vaultcdb.com/manifest/
    Limited Release:  https://cdb-1002-wkb-ipb.vaultcdb.com/manifest/

  This tool walks you through creating a manifest step by step and
  generates a valid manifest.json file automatically.
"""
},

{
    "triggers": [
        "study name not found",
        "study not found",
        "p-002",
        "study value",
        "study doesn't match",
        "study does not match",
        "wrong study name",
    ],
    "title": "RESOLVING: P-002 - Study Name Not Found",
    "content": """
RESOLVING: P-002 - STUDY NAME NOT FOUND
==========================================

CDB cannot find the study name specified in your manifest.json.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Open your manifest.json file.

  Step 2: Find the "study" value. Example:
          {"study": "MyStudyName", ...}

  Step 3: Go to Workbench and look at the Studies page.
          The study name shown there is what CDB expects.

  Step 4: Make sure your manifest "study" value matches EXACTLY:
          - Correct capitalization (case-sensitive)
          - No extra spaces before or after
          - No special characters that don't match

  Step 5: Also check the "study" column in your CSV files.
          The study name in the CSV data rows must match the
          manifest "study" value.

  Step 6: If your study name has spaces:
          - In manifest.json: use the actual name with spaces
            Example: "study": "My Clinical Study"
          - In CSV column data: replace spaces with underscores
            Example: My_Clinical_Study

  Step 7: Fix the manifest and/or CSV, re-ZIP, and re-upload.
"""
},

{
    "triggers": [
        "site not found",
        "d-002",
        "site value doesn't match",
        "site doesn't exist",
        "site does not exist",
        "site mismatch",
        "wrong site number",
        "site number doesn't match",
    ],
    "title": "RESOLVING: D-002 - Site Not Found",
    "content": """
RESOLVING: D-002 - SITE NOT FOUND (Warning)
==============================================

CDB cannot match a site value in your data to an existing site in Vault EDC.
This is a WARNING - the import continues but rows with unmatched sites
are SKIPPED.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Download the Issue Log:
          Import > Source > Packages > Package menu > "Download Logs"
          Open the Issue Log CSV.

  Step 2: Find the D-002 rows. They show which site values failed.

  Step 3: Check what sites exist in your study:
          Use CQL: CALL Sys_Sites
          This lists all sites with their Site Number and Site Name.

  Step 4: Compare the site values in your CSV to the actual site
          numbers/names in Vault EDC.

  Step 5: Common issues and fixes:
          - Leading zeros: CSV has "001" but EDC has "1"
          - Different naming: CSV has "Site A" but EDC has "SITE_A"
          - Site not yet created in EDC

  Step 6: You have two options to fix:

          OPTION A: Fix the data (change the CSV)
            Update the site values in your CSV to match Vault EDC.
            Re-ZIP and re-upload.

          OPTION B: Create a Key Mapping (don't change the CSV)
            Step 1: Go to Import > Key Mapping
            Step 2: Click "Key Map Template" > select "Site"
            Step 3: Download the template CSV
            Step 4: Fill in: Mapping Type, Site (EDC value),
                    Incoming Value (your CSV value)
            Step 5: Click "Import Mapping" > select "Site" > upload
            Step 6: Re-upload your data package
            Note: Mappings only apply to FUTURE imports.

  Step 7: Automatic reprocessing: If this is a production environment,
          CDB will automatically retry the import 24 hours later.
          If the site is created by then, the data will import.
"""
},

{
    "triggers": [
        "subject not found",
        "d-003",
        "subject doesn't match",
        "subject does not match",
        "subject doesn't exist",
        "subject mismatch",
        "wrong subject id",
    ],
    "title": "RESOLVING: D-003 - Subject Not Found",
    "content": """
RESOLVING: D-003 - SUBJECT NOT FOUND (Warning)
=================================================

CDB cannot match a subject ID in your data to an existing subject.
Rows with unmatched subjects are SKIPPED.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Download the Issue Log to find which subject IDs failed.

  Step 2: Check existing subjects:
          Use CQL: CALL Sys_Subjects
          This lists all subjects with their Subject Name and Site.

  Step 3: Compare your CSV subject values against existing subjects.

  Step 4: Common issues:
          - Subject not yet created (casebook not initiated)
          - Subject ID format mismatch (e.g., "SUBJ-001" vs "001")
          - Subject is at a different site than expected

  Step 5: Fixes:

          OPTION A: Ensure the subject casebook exists in EDC
            The subject must have a casebook created in Vault EDC
            before 3PD data can be imported for them.

          OPTION B: Create a Subject Key Mapping
            Import > Key Mapping > "Key Map Template" > "Subject"
            Map the incoming subject ID to the actual EDC subject ID.

          OPTION C: Wait for auto-reprocessing (production only)
            If the subject will be created soon, CDB retries in 24 hours.
"""
},

{
    "triggers": [
        "event not found",
        "d-004",
        "event doesn't match",
        "event does not match",
        "event not in casebook",
        "event mismatch",
        "wrong event name",
    ],
    "title": "RESOLVING: D-004 - Event Not Found",
    "content": """
RESOLVING: D-004 - EVENT NOT FOUND (Warning)
===============================================

CDB cannot match an event value in your data to an event in the
subject's casebook. Rows with unmatched events are SKIPPED.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Download the Issue Log to find which event values failed.

  Step 2: Check existing events:
          Use CQL: SHOW EVENTS
          This shows all event definitions in the study.

  Step 3: Compare your CSV event values against the event names.

  Step 4: Common issues:
          - Event name format mismatch (e.g., "Visit 1" vs "Visit_1")
          - Event not added to the subject's casebook yet
          - Using External ID when matching is set to Name (or vice versa)

  Step 5: Fixes:

          OPTION A: Fix event names in CSV to match EDC events

          OPTION B: Change event matching in manifest.json:
            Match on Name:        "edc_matching": {"event": {"target": ["name"]}}
            Match on External ID: "edc_matching": {"event": {"target": ["external_id"]}}
            Set a default event:  "edc_matching": {"event": {"default": "Unscheduled"}}
            Disable matching:     "edc_matching": {"event": false}

          OPTION C: Create an Event Key Mapping:
            Import > Key Mapping > "Key Map Template" > "Event"
            Map incoming event values to EDC event names/IDs.

          OPTION D: Wait for auto-reprocessing (production only).
"""
},

{
    "triggers": [
        "file could not be found",
        "f-001",
        "csv not found",
        "csv missing",
        "file missing from package",
        "file not in zip",
    ],
    "title": "RESOLVING: F-001 - File Could Not Be Found",
    "content": """
RESOLVING: F-001 - FILE COULD NOT BE FOUND
=============================================

The manifest.json references a CSV file that doesn't exist in the ZIP package.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Open your manifest.json and find all "filename" values.
          Example: "filename": "adverse_events.csv"

  Step 2: Extract your ZIP and list all files inside it.

  Step 3: Check for:
          - Missing file: The CSV listed in manifest doesn't exist in ZIP
            -> Add the missing CSV file to the ZIP
          - Filename mismatch: Different spelling or capitalization
            -> Filenames are CASE-SENSITIVE
            -> "AE.csv" is NOT the same as "ae.csv"
          - File inside a subfolder: CSVs must be at the ROOT of the ZIP
            -> Do NOT put files in a folder before zipping
            -> All files must be at the same level as manifest.json

  Step 4: Fix the issue:
          - Either add/rename the CSV file to match the manifest
          - Or update the manifest "filename" to match the actual file

  Step 5: Re-create the ZIP and re-upload.

  TIP: When creating the ZIP, select all files (manifest.json + CSVs)
  and zip them directly - don't zip a folder containing them.
"""
},

{
    "triggers": [
        "duplicate column",
        "f-004",
        "f-005",
        "duplicate column names",
        "duplicate headers",
        "same column name",
    ],
    "title": "RESOLVING: F-004/F-005 - Duplicate Column Names",
    "content": """
RESOLVING: F-004/F-005 - DUPLICATE COLUMN NAMES
===================================================

Your CSV file or manifest has columns with the same name.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Open your CSV file in a text editor (NOT Excel, which may
          hide duplicate headers).

  Step 2: Look at the first row (header row). Find any duplicate
          column names.

  Step 3: Rename the duplicates to be unique.
          Example: If you have two "Result" columns, rename them
          to "Result_1" and "Result_2".

  Step 4: Update your manifest.json to reference the new names
          if they are mapped items.

  Step 5: Re-ZIP and re-upload.
"""
},

{
    "triggers": [
        "how do i deploy",
        "how to deploy",
        "deploy listing",
        "deploy check",
        "deploy view",
        "deploy to production",
        "move to production",
        "promote to prod",
        "tst to production",
    ],
    "title": "HOW TO: Deploy a Listing, Check, or View to Production",
    "content": """
HOW TO: DEPLOY A LISTING, CHECK, OR VIEW TO PRODUCTION
=========================================================

Deployment moves approved objects from your TST (test) environment
to production. You must go through the approval workflow first.

══════════════════════════════════════════════════════════════════════════════
PHASE 1: GET YOUR OBJECT APPROVED (in TST)
══════════════════════════════════════════════════════════════════════════════

  Step 1:  Open the listing, check, or view you want to deploy.

  Step 2:  Click the Status dropdown (shows "Draft" initially).

  Step 3:  Select "Ready for Approval".
           (Optional) Enter a reason like "Tested and verified in TST"
           Click "Save".

  Step 4:  Now someone with approval authority needs to approve it.
           (This could be you if you have the right role.)
           Open the object again.

  Step 5:  Click the Status dropdown (shows "Ready for Approval").

  Step 6:  Select "Approved".
           (Optional) Enter a reason.
           Click "Save".

  The object is now Approved and ready for deployment.

══════════════════════════════════════════════════════════════════════════════
PHASE 2: DEPLOY TO PRODUCTION
══════════════════════════════════════════════════════════════════════════════

  Step 7:  Navigate to the "Deployments" tab.
           (Use the Navigation Drawer or Study menu.)

  Step 8:  For LISTINGS & CHECKS:
           Click the "Approved Listings" subtab.
           For VIEWS:
           Click the "Approved Views" subtab.

  Step 9:  Select the checkbox next to each object you want to deploy.
           (You can select up to 25 per page.)
           (Optional) Click "Select All" to select all on the page.

  Step 10: Click the "Deploy" button.

  Step 11: (Optional) Enter a reason for deployment.

  Step 12: Click "Confirm" in the dialog.

  Step 13: Monitor progress in the "Packages" subtab.
           Statuses: Queued -> In Progress -> Deployed (success)

══════════════════════════════════════════════════════════════════════════════
IMPORTANT NOTES
══════════════════════════════════════════════════════════════════════════════
  - If you edit an Approved object, it reverts to Draft status.
    You must go through approval again.
  - Deployment requires "Manage Deployments" permission.
  - If deployment shows "Error", contact Veeva Services.
  - Download the approval log: Open object > menu > "Approval Logs"
  - BEST PRACTICE: Download review listing CSV before deploying
    (CQL changes during deployment clear review progress).
"""
},

{
    "triggers": [
        "how do i create a check",
        "how to create a check",
        "create check",
        "new check",
        "automate query",
        "automate queries",
        "automated query",
        "set up check",
        "setup check",
    ],
    "title": "HOW TO: Create a Check to Automate Queries",
    "content": """
HOW TO: CREATE A CHECK TO AUTOMATE QUERIES
=============================================

Checks automatically generate queries on data that meets your criteria.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP: CREATE THE CHECK
══════════════════════════════════════════════════════════════════════════════

  Step 1:  Navigate to your Study in Workbench.

  Step 2:  Click "Create New" in the top menu.

  Step 3:  Select "Check".

  Step 4:  The Listing Builder opens. Configure your check:

           PROPERTIES tab:
             Drag properties from "Available" to "Selected Properties"
             (e.g., Subject Name, Site Name, Event Date)

           ITEMS tab:
             Drag the Forms and Items you want to check
             (e.g., Vital Signs > Systolic BP, Diastolic BP)

           ARRANGE tab:
             Reorder your columns by dragging them up/down

           ROWS tab:
             Select "By Subject" or "By Schedule" (default)

           COLUMNS tab:
             Select "Wide (Side by Side)" or "Stacked (Union)"

           SORT & FILTER tab:
             Add the conditions that define WHICH records should
             get a query. THIS IS THE KEY PART.
             Example: Systolic_BP > 180 (flags high blood pressure)

  Step 5:  Click "Preview" to verify the check shows the right data.

  Step 6:  Click "Validate and Save".

  Step 7:  Enter a Title, Short Title, Category, Description, Objective.

  Step 8:  Click "Save".

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP: ADD THE AUTOMATED QUERY ACTION
══════════════════════════════════════════════════════════════════════════════

  The check is now "Undefined" (it finds records but doesn't do anything).
  Now you need to tell it to CREATE QUERIES:

  Step 9:  Go to the Checks page > "Undefined" tab.

  Step 10: Click the check Title to open it.

  Step 11: Click the "Actions" menu.

  Step 12: Select "Automated Query Action".

  Step 13: In the Query Action panel, configure:

           "Create Query on":
             Select which column the query should be placed on.
             Example: Select "Systolic_BP"

           "Exclude Items with Existing Queries":
             Check which query types to skip if already present:
             [ ] Manual    - Skip if a manual query exists
             [ ] EDC System - Skip if an EDC rule query exists
             [ ] Workbench Check - Skip if another check query exists

           "Query Message":
             Type the message that will appear in the query.
             Example: "Please verify: Systolic BP is above 180 mmHg."

           (Optional) Insert column values dynamically:
             Use the dropdown to add tokens like {Systolic_BP}
             Example: "Systolic BP value of {Systolic_BP} exceeds limit."

  Step 14: Click "Save".

  Step 15: The check moves to the "Automated" tab and will run:
           - Immediately upon save
           - Every hour after that
           - Upon deployment

══════════════════════════════════════════════════════════════════════════════
WHAT HAPPENS NEXT
══════════════════════════════════════════════════════════════════════════════
  - CDB evaluates all data against your check criteria every hour
  - For every matching record, it creates an Open query automatically
  - You can see created queries in the Query Actions panel of the check
  - Queries appear in the Queries page and on the data listings
  - When data is corrected and no longer matches, the query auto-closes
  - If you DELETE the check, all its outstanding queries are closed
"""
},

{
    "triggers": [
        "how do i create a custom listing",
        "how to create a listing",
        "create listing",
        "new listing",
        "custom listing",
        "make a listing",
        "build a listing",
        "listing builder",
    ],
    "title": "HOW TO: Create a Custom Listing",
    "content": """
HOW TO: CREATE A CUSTOM LISTING
==================================

There are two ways: the visual Listing Builder (no-code) or writing CQL.

══════════════════════════════════════════════════════════════════════════════
METHOD 1: LISTING BUILDER (Recommended for beginners)
══════════════════════════════════════════════════════════════════════════════

  Step 1:  Navigate to your Study in Workbench.

  Step 2:  Click "Create New" in the top menu.

  Step 3:  Select "Listing".

  Step 4:  PROPERTIES section:
           Drag properties from "Available" to "Selected Properties".
           These are your header columns like:
             - Subject Name  (subject identifier)
             - Site Name     (site/location)
             - Event Name    (visit name)
             - Event Date    (visit date)
           Click "Remove" on any you don't want.

  Step 5:  Click "Items" in the Listing Builder menu.

  Step 6:  Drag the Forms you want to include.
           You can expand a form to pick specific Items within it.
           Example: Expand "Vital Signs" and drag just "Systolic BP"
                    and "Diastolic BP" instead of the whole form.
           Click "Remove" on any you don't want.

  Step 7:  Click "Arrange".
           Drag items up/down to set your preferred column order.

  Step 8:  Click "Rows" to choose how data is structured:
           "By Subject"  = One row per subject with all visits combined
           "By Schedule"  = Separate row per visit (this is the DEFAULT
                            and most common choice)

  Step 9:  Click "Columns" to choose column structure:
           "Wide (Side by Side)" = Each item is its own column (DEFAULT)
           "Stacked (Union)"     = Multiple items share a column (max 5)

  Step 10: Click "Aliases" to rename columns if you want custom headers.
           Example: Rename "Subject_Date_of_Birth" to "DOB"

  Step 11: Click "Sort & Filter" to add default sorting and filters.
           Example: Sort by Subject Name ascending
           Example: Filter where @Form.Status = 'submitted__v'

  Step 12: Click "Preview" to see your listing in a new window.
           Does it look right? If not, go back and adjust.

  Step 13: Click "Validate and Save".

  Step 14: Fill in the save dialog:
           Title:    A unique name for your listing
           Category: Choose existing or type a new one
           Access:   "Public" (everyone can see) or "Private" (only you)
           Review:   Check "Enabled" if this is a Review Listing
           Description: Briefly describe what this listing shows

  Step 15: Click "Save". Done!

══════════════════════════════════════════════════════════════════════════════
METHOD 2: USING CQL (For experienced users)
══════════════════════════════════════════════════════════════════════════════

  Step 1: Open any existing Core Listing or custom listing as a
          starting point.

  Step 2: Click "CQL Editor" from the Actions menu.

  Step 3: Write or modify the CQL query. Example:
          SELECT @HDR.Subject.Name, @HDR.Event.Name, @HDR.Event.Date,
                 VS.Systolic_BP, VS.Diastolic_BP
          FROM Vital_Signs AS VS
          WHERE @Form.Status = 'submitted__v'
          ORDER BY @HDR.Subject.Name ASC

  Step 4: Click "Apply" to preview the results.

  Step 5: If it looks right, go to the Listing menu > "Save As".

  Step 6: Enter Title, Category, Access, Review, Description.

  Step 7: Click "Save".

══════════════════════════════════════════════════════════════════════════════
AFTER CREATING YOUR LISTING
══════════════════════════════════════════════════════════════════════════════
  - Your listing appears on the Listings page under Public or Private
  - To edit: Open it > Actions > "Modify" (Builder) or "CQL Editor"
  - To export: Open it > Listing menu > "Generate CSV"
  - To copy to another study: Listing menu > "Copy to"
  - To delete: Listings page > hover Title > menu > "Delete Listing"
"""
},

{
    "triggers": [
        "how do i import third party data",
        "how to import 3pd",
        "import third party",
        "import 3rd party",
        "3pd import steps",
        "upload data package",
        "upload 3pd",
        "package loader",
        "ftp upload",
    ],
    "title": "HOW TO: Import 3rd Party Data (3PD) Step by Step",
    "content": """
HOW TO: IMPORT 3RD PARTY DATA (3PD)
======================================

This is the complete process from preparing your data to verifying
the import succeeded.

══════════════════════════════════════════════════════════════════════════════
PREREQUISITES (Before you start)
══════════════════════════════════════════════════════════════════════════════
  Make sure these exist FIRST:
    [ ] Study is created in Vault
    [ ] Study Sites are created
    [ ] Casebook Definition is published in EDC Studio
    [ ] Casebook records exist for each Subject you're importing data for
    [ ] You have: Workbench Tab, View Import, API Access permissions

══════════════════════════════════════════════════════════════════════════════
STEP 1: PREPARE YOUR CSV DATA FILES
══════════════════════════════════════════════════════════════════════════════
  Create one CSV file per data collection form.

  REQUIRED COLUMNS (must be in every CSV):
    Study    -> Must match the study name in CDB
    Site     -> Site number (matches Vault EDC site number)
    Subject  -> Subject ID (matches the Name field in EDC)
    Event    -> Event/visit name for this data row

  OPTIONAL COLUMNS:
    Form           -> Form name (only needed for multi-form CSVs)
    FormSequence   -> Sequence number (only for repeating forms)
    ItemGroup      -> Item Group name (for multi-group forms)
    ItemGroupSeq   -> Sequence (for repeating item groups)

  Then add your DATA COLUMNS (lab results, vital signs, etc.)

  RULES:
    - Column names are CASE-SENSITIVE
    - Replace spaces with underscores in data column names
    - Maximum 410 data columns per file
    - Do NOT use "Studyname", "Sitename", or "Subjectname" as headers

══════════════════════════════════════════════════════════════════════════════
STEP 2: CREATE THE MANIFEST FILE
══════════════════════════════════════════════════════════════════════════════
  Save as exactly "manifest.json" (lowercase, case-sensitive).

  MINIMAL EXAMPLE:
    {
      "study": "YourStudyName",
      "source": "Labs",
      "data": [
        {
          "filename": "chemistry.csv",
          "study": "Study",
          "site": "Site",
          "subject": "Subject",
          "event": "Event"
        }
      ]
    }

  The "source" value identifies this data source. It must be unique
  within the study and cannot be "EDC".

  TO ADD ITEM TYPE DEFINITIONS (optional but recommended):
    {
      "filename": "chemistry.csv",
      "study": "Study",
      "site": "Site",
      "subject": "Subject",
      "event": "Event",
      "items": {
        "Hemoglobin": {"type": "float", "precision": 1, "label": "HGB"},
        "WBC": {"type": "float", "precision": 2},
        "Collection_Date": {"type": "date", "format": "yyyy-MM-dd"}
      }
    }

  TIP: Use the CDB Manifest Builder tool instead of writing JSON by hand:
    https://cdb-1-wkb-ipb.vaultcdb.com/manifest/

══════════════════════════════════════════════════════════════════════════════
STEP 3: CREATE THE ZIP PACKAGE
══════════════════════════════════════════════════════════════════════════════
  Step 1: Put manifest.json and all CSV files in the SAME FOLDER
  Step 2: Select ALL files (not the folder)
  Step 3: Right-click > "Compress" or "Send to > Compressed folder"
  Step 4: Name it: "StudyName_Source_YYYYMMDD.zip"

  CRITICAL: Files must be at the ROOT of the ZIP, NOT inside a subfolder.

══════════════════════════════════════════════════════════════════════════════
STEP 4: UPLOAD THE PACKAGE
══════════════════════════════════════════════════════════════════════════════

  OPTION A: CDB PACKAGE LOADER (easiest)
    Step 1: In Workbench, click "Upload Data Packages" in the top
            navigation bar, OR click "Package Loader" in the
            Navigation Drawer.
    Step 2: Drag and drop your ZIP file into the upload area.
            (Or click "Browse" to find it.)
    Step 3: Click "Upload".
    Limits: Max 10 files at once, 200 MB each.

  OPTION B: FTP (for large files or automation)
    Server:     {your-vault-DNS}.veevavault.com
    Port:       21
    Encryption: FTPS (explicit TLS) - REQUIRED
    Username:   {DNS}.veevavault.com+{your_username}
    Password:   Your Vault login password
    Transfer:   Binary mode
    Directory:  Upload to the "workbench" folder
    Timeout:    Set to at least 180 seconds

══════════════════════════════════════════════════════════════════════════════
STEP 5: MONITOR THE IMPORT
══════════════════════════════════════════════════════════════════════════════
  Step 1: Go to Import (Navigation Drawer).
  Step 2: Find your Source in the list.
  Step 3: Click "Packages" to see import packages.
  Step 4: Watch the status:

    Queued       -> Waiting (be patient)
    In Progress  -> Running
    Complete     -> Success! Check your listings.
    Complete (w) -> Imported with some warnings (check Issue Log)
    Error        -> Failed (download logs - see Step 6)
    Paused       -> Needs approval (see Step 6b)

══════════════════════════════════════════════════════════════════════════════
STEP 6: IF SOMETHING GOES WRONG
══════════════════════════════════════════════════════════════════════════════

  6a. IF STATUS IS "ERROR":
    Step 1: Click the Package menu > "Download Logs"
    Step 2: Open the Issue Log CSV
    Step 3: Find the error codes (P-001, F-001, D-003, etc.)
    Step 4: Type the error code into this assistant for specific help

  6b. IF STATUS IS "PAUSED" ("Source has changes requiring approval"):
    Step 1: Click "Packages" for the Source
    Step 2: Filter by "Pending Approvals"
    Step 3: Click Package menu > "View Package Details"
    Step 4: Click the "Differences" tab to see what changed
    Step 5: Click "Approve Package" or "Reject Package"
    Step 6: Enter a reason (optional) > Confirm

  6c. IF LISTING IS EMPTY AFTER IMPORT:
    Step 1: Open any other Core Listing first, then go back
    Step 2: Check if the import status is truly "Complete"
    Step 3: Check CQL WHERE clause (may filter out data)
    Step 4: Check permissions (Restricted Data Access)
"""
},

{
    "triggers": [
        "how do i export data",
        "how to export",
        "create export",
        "export definition",
        "generate export package",
        "download export",
        "export csv",
        "export sas",
    ],
    "title": "HOW TO: Export Data from CDB",
    "content": """
HOW TO: EXPORT DATA FROM CDB
================================

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP: CREATE AN EXPORT DEFINITION
══════════════════════════════════════════════════════════════════════════════

  Step 1: Navigate to Export > Definitions.

  Step 2: Click "Create".

  Step 3: Enter a Title for your export (e.g., "Weekly Lab Export").

  Step 4: (Optional) Enter a Description.

  Step 5: Select the Export Type:
          "None" (Custom) = Only your selected listings, your way
          "Raw"           = ALL core listings + system listings +
                            RawDate columns + unit translations +
                            codelist decode columns (comprehensive)

  Step 6: Drag listings from "Available Listings" on the left
          into "Selected Listings" on the right.

  Step 7: (Optional) Set Short Titles for each listing.
          The short title becomes the CSV/SAS filename in the package.

  Step 8: Click "Save".

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP: GENERATE & DOWNLOAD A PACKAGE
══════════════════════════════════════════════════════════════════════════════

  Step 9:  On the Export > Definitions page, find your definition.

  Step 10: Click on it to open it, or click the Export menu.

  Step 11: Select "Generate Package".

  Step 12: Choose your format: CSV or SAS.

  Step 13: Wait for the package to generate. You'll see a notification
           in the bottom-left corner when it's ready.

  Step 14: Click "Download" to get the ZIP file.

  NOTE: If opening CSVs in Excel, set encoding to UTF-8 to avoid
        garbled characters. Packages expire after 30 days.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP: SCHEDULE RECURRING EXPORTS
══════════════════════════════════════════════════════════════════════════════

  Step 15: Open the Export Definition.

  Step 16: Click the Export menu > "Properties".

  Step 17: Click "Edit".

  Step 18: Click "Add Schedule".

  Step 19: Check the "Schedule" checkbox.

  Step 20: Set the start date, time (in UTC), and interval:
           Daily, Weekly, or Monthly.

  Step 21: Choose format: CSV or SAS.

  Step 22: (Optional) Enable "Delivery" and select an FTP destination
           to automatically send the package to an FTP server.

  Step 23: Click "Save".

  You can add up to 5 schedules per export definition.
  To pause a schedule: uncheck the "Schedule" checkbox (doesn't delete it).
"""
},

{
    "triggers": [
        "how do i write cql",
        "cql syntax",
        "cql examples",
        "cql help",
        "cql query",
        "write a query",
        "cql basics",
        "cql tutorial",
        "select from where",
    ],
    "title": "CQL Quick Start Guide with Examples",
    "content": """
CQL QUICK START GUIDE
========================

CQL (Clinical Query Language) is the query language used in CDB Workbench
to define what data appears in listings, checks, and views.

══════════════════════════════════════════════════════════════════════════════
BASIC STRUCTURE
══════════════════════════════════════════════════════════════════════════════

  SELECT [what columns to show]
  FROM   [which forms to pull data from]
  WHERE  [filter conditions]          -- optional
  ORDER BY [sort order]               -- optional

══════════════════════════════════════════════════════════════════════════════
EXAMPLE 1: SIMPLE LISTING (Show all data from a form)
══════════════════════════════════════════════════════════════════════════════

  SELECT @HDR, *
  FROM Demographics

  @HDR = standard header columns (Subject, Site, Event, etc.)
  *    = all items from the form

══════════════════════════════════════════════════════════════════════════════
EXAMPLE 2: SPECIFIC COLUMNS WITH ALIASES
══════════════════════════════════════════════════════════════════════════════

  SELECT @HDR.Subject.Name AS "Subject",
         @HDR.Site.Number AS "Site",
         @HDR.Event.Date AS "Visit Date",
         VS.Systolic_BP AS "Systolic",
         VS.Diastolic_BP AS "Diastolic"
  FROM Vital_Signs AS VS

══════════════════════════════════════════════════════════════════════════════
EXAMPLE 3: FILTERING DATA (WHERE clause)
══════════════════════════════════════════════════════════════════════════════

  SELECT @HDR, *
  FROM Vital_Signs
  WHERE @Form.Status = 'submitted__v'
    AND Systolic_BP > 140

  Common status values:
    'submitted__v'               = Submitted forms
    'in_progress_post_submit__v' = In Edit forms
    'blank__v'                   = Blank forms
    'in_progress__v'             = In Progress forms

══════════════════════════════════════════════════════════════════════════════
EXAMPLE 4: JOINING MULTIPLE FORMS
══════════════════════════════════════════════════════════════════════════════

  -- Comma join (default, aligns by subject+event):
  SELECT @HDR, Demographics.Sex, Vital_Signs.Systolic_BP
  FROM Demographics, Vital_Signs

  -- ON SUBJECT join (across different events):
  SELECT @HDR, Demographics.Sex, Vital_Signs.Systolic_BP
  FROM Demographics, Vital_Signs ON SUBJECT

  -- LEFT JOIN (keep all left rows, match right where possible):
  SELECT ae.AETERM, cm.CMTRT
  FROM AE AS ae LEFT JOIN CM AS cm
       ON ae.@Form.Subject.ID = cm.@Form.Subject.ID

══════════════════════════════════════════════════════════════════════════════
EXAMPLE 5: AGGREGATE FUNCTIONS (Counts, Averages)
══════════════════════════════════════════════════════════════════════════════

  SELECT @HDR.Site.Number,
         COUNT(@HDR.Subject.Name) AS "Subject Count",
         AVG(Vital_Signs.Systolic_BP) AS "Avg Systolic"
  FROM Vital_Signs
  GROUP BY @HDR.Site.Number

══════════════════════════════════════════════════════════════════════════════
EXAMPLE 6: CONDITIONAL LOGIC (IF / CASE)
══════════════════════════════════════════════════════════════════════════════

  SELECT @HDR,
         Systolic_BP,
         IF(Systolic_BP > 140, 'HIGH', 'NORMAL') AS "BP Status"
  FROM Vital_Signs

  SELECT @HDR,
         CASE
           WHEN Age < 18 THEN 'Minor'
           WHEN Age BETWEEN 18 AND 65 THEN 'Adult'
           ELSE 'Senior'
         END AS "Age Group"
  FROM Demographics

══════════════════════════════════════════════════════════════════════════════
EXAMPLE 7: DATE FUNCTIONS
══════════════════════════════════════════════════════════════════════════════

  SELECT @HDR,
         @HDR.Event.Date,
         DATE_FORMAT(@HDR.Event.Date, '%Y-%m-%d') AS "Formatted Date",
         DATEDIFF(CURDATE(), @HDR.Event.Date) AS "Days Since Visit"
  FROM Vital_Signs

══════════════════════════════════════════════════════════════════════════════
EXPLORING YOUR STUDY STRUCTURE
══════════════════════════════════════════════════════════════════════════════

  SHOW FORMS              -- List all forms in the study
  SHOW EVENTS             -- List all events
  SHOW VIEWS              -- List all views
  DESCRIBE FORM VitalSigns -- See all items in a form
  SHOW CODELIST Gender     -- See codelist values for an item
  CALL Sys_Subjects        -- See all subjects
  CALL Sys_Sites           -- See all sites

  TIP: Type "25" in this assistant for the FULL CQL Reference
       with all functions, operators, and properties.
"""
},

{
    "triggers": [
        "csv looks wrong",
        "csv garbled",
        "csv encoding",
        "csv characters",
        "excel garbled",
        "special characters",
        "utf-8",
        "unicode",
    ],
    "title": "RESOLVING: CSV File Looks Garbled / Encoding Issues",
    "content": """
RESOLVING: CSV FILE LOOKS GARBLED / ENCODING ISSUES
======================================================

If your exported CSV shows strange characters when opened in Excel:

══════════════════════════════════════════════════════════════════════════════
FIX FOR EXCEL
══════════════════════════════════════════════════════════════════════════════

  Step 1: Do NOT double-click the CSV to open it.

  Step 2: Open Excel first (empty workbook).

  Step 3: Go to Data > From Text/CSV (or "Get External Data").

  Step 4: Browse to and select your CSV file.

  Step 5: In the import dialog, set "File Origin" or "Encoding" to:
          65001: Unicode (UTF-8)

  Step 6: Click "Load" or "Import".

  The data should now display correctly with proper characters.

  CDB exports all files in UTF-8 encoding. Excel defaults to a
  different encoding which causes garbled characters for accented
  letters, special symbols, and non-English text.
"""
},

{
    "triggers": [
        "source value not provided",
        "p-003",
        "missing source",
        "no source in manifest",
    ],
    "title": "RESOLVING: P-003 - Source Value Not Provided",
    "content": """
RESOLVING: P-003 - SOURCE VALUE NOT PROVIDED
================================================

Your manifest.json is missing the "source" parameter.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Open your manifest.json file.

  Step 2: Add the "source" field at the top level. Example:
          {
            "study": "MyStudy",
            "source": "Labs",      <-- ADD THIS
            "data": [...]
          }

  Step 3: The source name:
          - Identifies this data source (e.g., "Labs", "ECG", "PK")
          - Must be UNIQUE within the study
          - CANNOT be "EDC" (that's reserved for Veeva EDC data)
          - Will appear in the Source column on listings

  Step 4: Save, re-ZIP, and re-upload.
"""
},

{
    "triggers": [
        "no access",
        "user does not have access",
        "p-004",
        "permission denied",
        "access denied",
        "can't access study",
        "cannot access study",
    ],
    "title": "RESOLVING: P-004 - User Does Not Have Access to Study",
    "content": """
RESOLVING: P-004 - USER DOES NOT HAVE ACCESS TO STUDY
========================================================

Your user account doesn't have access to the study specified in the manifest.

══════════════════════════════════════════════════════════════════════════════
STEP-BY-STEP FIX
══════════════════════════════════════════════════════════════════════════════

  Step 1: Check the "study" value in your manifest.json.
          Is the study name correct? (case-sensitive, exact match)

  Step 2: If the study name IS correct, you need access:
          Contact your Study Administrator or User Administrator
          and request access to the study. You need one of:
            - CDMS Lead Data Manager role
            - CDMS Data Manager role
            - Custom role with "View Import" and "API Access" permissions

  Step 3: If uploading via FTP, verify your FTP credentials:
          Username: {DNS}.veevavault.com+{your_username}
          The username must be for an account with study access.

  Step 4: Once access is granted, re-upload the package.
"""
},

]


# KNOWLEDGE_BASE, TOPIC_INDEX, TOPIC_MENU, and FOLLOW_UPS are imported
# from cdb_knowledge_data.py (38 enriched topics from Veeva documentation)


# ============================================================================
# SEARCH ENGINE
# ============================================================================

def search_scenarios(user_input):
    """Search scenarios first - these match specific UI messages and situations."""
    user_lower = user_input.lower().strip()
    best_match = None
    best_score = 0

    for scenario in SCENARIOS:
        score = 0
        for trigger in scenario["triggers"]:
            # Exact trigger match (highest score)
            if trigger in user_lower:
                trigger_len = len(trigger)
                score = max(score, trigger_len * 3 + 100)
            # Check if user input is inside the trigger
            elif user_lower in trigger:
                score = max(score, len(user_lower) * 2 + 50)
            else:
                # Word overlap scoring
                trigger_words = set(trigger.split())
                user_words = set(user_lower.split())
                overlap = trigger_words & user_words
                meaningful = {w for w in overlap if len(w) > 2}
                if len(meaningful) >= 2:
                    score = max(score, len(meaningful) * 15)
                # Fuzzy match
                ratio = SequenceMatcher(None, user_lower, trigger).ratio()
                if ratio > 0.65:
                    score = max(score, int(ratio * 60))

        if score > best_score:
            best_score = score
            best_match = scenario

    return best_match, best_score


def search_topics(user_input, top_n=3):
    """Search topic knowledge base."""
    user_lower = user_input.lower().strip()
    stop_words = {"how", "do", "i", "can", "what", "is", "the", "a", "an", "to",
                  "in", "my", "me", "it", "this", "that", "for", "of", "with",
                  "does", "should", "would", "could", "where", "when", "why",
                  "about", "from", "into", "on", "are", "was", "were", "be"}
    meaningful = [w for w in user_lower.split() if w not in stop_words and len(w) > 1]

    scores = {}
    for key, topic in KNOWLEDGE_BASE.items():
        score = 0
        for kw in topic["keywords"]:
            if kw in user_lower:
                score += len(kw.split()) * 15 + (len(kw.split()) - 1) * 10
        for kw in topic["keywords"]:
            kw_words = set(kw.split())
            matched = sum(1 for w in meaningful if w in kw_words or any(w in k for k in kw_words))
            if matched:
                score += matched * 5
        for kw in topic["keywords"]:
            for word in meaningful:
                if len(word) > 2 and word in kw:
                    score += 3
        title_lower = topic["title"].lower()
        for word in meaningful:
            if word in title_lower:
                score += 7
        content_lower = topic["content"].lower()
        for word in meaningful:
            if len(word) > 3 and word in content_lower:
                score += 1
        for kw in topic["keywords"]:
            ratio = SequenceMatcher(None, user_lower, kw).ratio()
            if ratio > 0.7:
                score += int(ratio * 8)
        if score > 0:
            scores[key] = score

    sorted_topics = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return sorted_topics[:top_n]


def format_response(content, title=None):
    """Format content for display."""
    sep = "=" * 78
    if title:
        return f"\n{sep}\n{content}\n{sep}\n"
    return f"\n{sep}\n{content}\n{sep}\n"


# ============================================================================
# MAIN
# ============================================================================

def main():
    last_topic = None

    print("""
==============================================================================

    CDB WORKBENCH ASSISTANT v2.0
    ==============================

    Your interactive guide for Veeva CDB Workbench processes.

    HOW TO USE:
      - Type a QUESTION:  "How do I create a custom listing?"
      - Type a NUMBER:    "6" to jump to Checks
      - PASTE A MESSAGE:  "This source has changes that requires an approval"
      - Type ERROR CODE:  "P-001" or "D-003" for specific fix steps

    Type 'menu' to see all topics, or just ask your question!

==============================================================================
""")
    print(TOPIC_MENU)

    while True:
        try:
            user_input = input("\n  YOU > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n  Goodbye! Happy data cleaning!\n")
            break

        if not user_input:
            continue

        input_lower = user_input.lower().strip()

        # Commands
        if input_lower in ("quit", "exit", "q", "bye"):
            print("\n  Goodbye! Happy data cleaning!\n")
            break
        if input_lower in ("menu", "m", "topics", "list"):
            print(TOPIC_MENU)
            continue
        if input_lower in ("help", "h", "?"):
            print("""
  HOW TO USE THIS ASSISTANT:

    1. ASK A QUESTION in plain English:
       "How do I create a custom listing?"
       "How do I deploy a check to production?"

    2. PASTE an exact message you see in CDB:
       "This source has changes that requires an approval"

    3. TYPE AN ERROR CODE for specific fix steps:
       "P-001", "D-003", "F-001", etc.

    4. TYPE A NUMBER (1-24) to jump to a topic.

    5. TYPE 'menu' to see all topics.

  The assistant searches scenarios FIRST, so specific situations
  always get the most targeted, detailed answer.
""")
            continue

        # 1. Direct topic number
        if input_lower in TOPIC_INDEX:
            key = TOPIC_INDEX[input_lower]
            print(format_response(KNOWLEDGE_BASE[key]["content"]))
            last_topic = key
            if key in FOLLOW_UPS:
                print("  WHAT'S NEXT?")
                for f in FOLLOW_UPS[key]:
                    print(f"    -> {f}")
            continue

        # 2. Search SCENARIOS first (specific UI messages, errors, situations)
        scenario, s_score = search_scenarios(user_input)

        # 3. Search TOPICS
        topic_matches = search_topics(user_input)
        t_score = topic_matches[0][1] if topic_matches else 0

        # 4. Decide: scenario wins if score is high enough
        if scenario and s_score >= 30 and s_score >= t_score:
            print(format_response(scenario["content"]))
            continue

        # 5. Topic match
        if topic_matches and t_score >= 8:
            best_key = topic_matches[0][0]
            print(format_response(KNOWLEDGE_BASE[best_key]["content"]))
            last_topic = best_key

            # Show related topics if close scores
            if len(topic_matches) > 1 and topic_matches[1][1] >= t_score * 0.5:
                print("  RELATED TOPICS:")
                for key, score in topic_matches[1:3]:
                    if score >= 5:
                        for num, k in TOPIC_INDEX.items():
                            if k == key:
                                print(f"    -> Type '{num}' for: {KNOWLEDGE_BASE[key]['title']}")
                                break

            if best_key in FOLLOW_UPS:
                print("\n  WHAT'S NEXT?")
                for f in FOLLOW_UPS[best_key]:
                    print(f"    -> {f}")
            continue

        # 6. Scenario as fallback even with lower score
        if scenario and s_score >= 15:
            print(format_response(scenario["content"]))
            continue

        # 7. No match
        print("""
  I couldn't find a specific match. Try one of these:

    - Paste the EXACT message you see in CDB Workbench
    - Type an error code like "P-001" or "D-003"
    - Ask a specific question: "How do I create a custom listing?"
    - Type 'menu' to browse all 24 topics
    - Type a number (1-24) to jump to a topic

  COMMON QUESTIONS:
    "this source has changes that requires an approval"
    "how do i import 3rd party data"
    "how do i create a check"
    "how do i deploy to production"
    "my listing shows no data"
    "how do i export data"
""")


if __name__ == "__main__":
    main()
