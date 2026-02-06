=== PAGE: Creating Listings, Checks & Views with the Listing Builder ===
URL: https://cdmshelp.veeva.com/gr/monitors/cdb/listing-builder/

## Creating Listings, Checks & Views with the Listing Builder

With the Listing Builder, you can create listings, checks, and views in a UI interface, instead of creating them with CQL. The method is the same for all three objects.

---

## Create a Listing, Check, or View

To create a listing, check, or view:

1. Navigate to the **Workbench** tab.
2. On the **Studies** listing, click your **Study** to open it.
3. From the **Create New** menu in the top navigation bar, select the object you want to create: **Listing**, **Check**, or **View**.
   - [Screenshot: Create New menu showing Listing, Check, and View options]
4. This opens the Listing Builder. Follow the instructions on this page to select the data to display, define the structure of your listing, and configure your display options.

---

## Select Properties & Items to Display

The first stage of listing creation is to select those properties and items to display.

For a complete list of properties, see the CQL Reference.

Properties are divided into two groups: **Study** and **Items**. Study properties are operational projection elements (`@HDR` properties) and form or item group properties (`@Form` and `@ItemGroup`). Items are data collection _Items_ from individual _Forms_. Codelist _Items_ can display both coded and decoded values.

### How to Add Properties

Drag and drop properties from **Available Properties** to **Selected Properties** to add them to your listing. You will be able to reorder these properties in a later stage. As you add properties, CDB will show a count of properties added in the **Listing Builder Navigation**.

- [Screenshot/GIF: Animated drag-and-drop of properties from Available Properties to Selected Properties]
- [Screenshot: Property count indicator in the Listing Builder Navigation]

Study properties are grouped by object: Study, Site, Subject, EventGroup, Event, Form, and Item Group. You can drag over an **Object** to add all of its properties, or you can click to expand the object and drag individual properties.

Listings automatically include certain study properties. These defaults are defined by administrators in the Core Data Listings configuration settings.

Item properties are grouped by form and view. You can drag and drop a **Form** to add all of its items, and you can drag and drop a **View** to add all of its columns. You can also search for and select individual _Items_ using **Search for properties**.

Enter your item's _Name_ in the **Search for properties** field. CDB searches as you type.

When you search for an _Item_ with **Forms** selected, CDB searches for _Items_ on _Forms_. When you search for an _Item_ with **Views** selected, CDB searches for _Items_ on _Views_. If the same _Item_ is used in multiple locations, CDB also displays the _Item Group_ for the _Item_ in the search results.

- [Screenshot: Search for items showing search results with Item Group names]

**Form Limit**: You can only select _Items_ from up to 10 (ten) _Forms_.

Once you add an _Item_, you can expand it in the **Selected Properties** area to show additional options. These add additional columns for the _Item_ based on the item's data type, such as additional date formats or operational details. Certain columns are included by default. These defaults are defined by administrators in the Core Data Listings configuration settings. In the example below, CDB will include a column for both the **Imputed Date** and the **SDTM Date** for the aestart item.

- [Screenshot: Item properties expanded showing Imputed Date and SDTM Date options for the aestart item]

### How to Remove Properties

You can remove properties by clicking **Remove** in the **Selected Properties** area.

### Listing Builder: Selecting Items and Properties (Video)

_Last Updated: 23R3_

This video demonstrates how to select Items and Properties when building a listing, check, or view in the Listing Builder.

---

## Define the Structure of the Listing

In the **Structure** stage, you can define structural options for your rows and columns.

### Row Structure

Selecting the row structure enables you to choose whether or not to align the data dependent or independent of the study schedule. There are two options available:

- **By Subject**: This option attempts to display data from multiple forms across events in a single row for the subject, independent of the study schedule, and displays all data where subjects match across events. Any selected schedule-related fields, such as Event Date or Event Name are set to null in the listing.
- **By Schedule**: This option displays form data from different events on separate rows. We recommend this option if schedule-related fields are required. This is the default option for all core listings.

For example, a listing includes _Items_ from two _Events_: _Visit 1_ (_Gender_ item) and _Visit 2_ (_Test Result_). If you choose **By Subject** for row structure, the listing will have one row per subject, displaying each _Item_ as a column in the listing with the values from the appropriate event populated. If you choose **By Schedule** for row structure, CDB considers the study schedule having two events, and so creates a row for each _Event_. For the row where the _Event_ doesn't include an _Item_, CDB will have a null value ("--") in that item's column.

### Column Structure

Defining the column structure enables you to combine for instance data from different sources into stacked columns lending to a more narrow readable Listing. There are two options available:

- **Wide (Side by Side)**: With this option, each column represents a single unique item or item property.
- **Stacked (Union)**: With this option, each column can contain multiple items or item properties stacked together, where the user can include up to five (5) items and/or item properties per column. When multiple instances of an item name are shown, the item group name is displayed in parentheses.

#### Creating Stacks

When you choose **Stacked (Union)** for row structure, you can stack multiple _Items_ or _Item Properties_ together.

1. For **Column Structure**, select **Stacked (Union)**.
2. Select **Columns** to stack. These columns must use the same data type.
3. Optional: To add additional rows to your stacks, click **Stack**. To remove a row, click **Delete**.

You can include up to five (5) stacks.

### Listing Builder: Setting Listing Structure (Video)

_Last Updated: 23R3_

This video demonstrates how to set listing structure in the Listing Builder.

---

## Configure the Display Options

There are three configurable display options: **Aliases**, **Arrange**, and **Sort & Filter**.

### Aliases

You can define aliases (column headers) in the **Aliases** step. This is the same as using `AS` in CQL. Enter a value for **Column Alias** in for each column that you want to rename. By default, stacked columns use the name of the top item, so we recommend using an alias that describes the entire stack.

**Alias Uniqueness**: An alias must be unique at the listing level.

### Arrange

In the Arrange step, you can reorder your columns and stacks. Drag and drop columns and stacks into the desired order. You can also use the **Move to Top**, **Move Up**, **Move Down**, and **Move to Bottom** buttons to move columns and stacks into the desired position.

- [Screenshot: Position buttons showing Move to Top, Move Up, Move Down, and Move to Bottom]

### Sort & Filter

#### How to Sort

You can sort your listing by multiple columns:

1. Locate the column you want to sort by.
2. In that column, hover to show the **Sort & Filter** button.
3. Click **Sort & Filter**.
4. Click to expand **Sort by**.
5. Select **Ascending** or **Descending** for the sort order.

To reset (remove) a sort order from a column, open the **Sort & Filter** menu, expand **Sort by**, and click **Reset**.

#### How to Filter

You can apply filters to your columns to limit the data returned. Note that these are AND filters.

1. Locate the column you want to sort by.
2. In that column, hover to show the **Sort & Filter** button.
3. Click **Sort & Filter**.
4. Click to expand **Condition**.
5. Select an **Operator**. Workbench uses the entered **Value** and chosen **Operator** to compare the values within the column. Learn more about the available comparison operators in the CQL Reference.
6. If required, enter a **Value** compare values against. Note that you can only use a static value and not a function. For dates, use the YYYY-MM-DD format or use the calendar picker.
7. You can also filter by comparisons. After selecting an **Operator**, click **Compare**. Then, you can select from the available columns.
   - [Screenshot: Compare button in filter interface]
   - [Screenshot: Filter showing comparison with another column selected]
8. Click **OK**.

To reset (remove) a filter from a column, open the **Sort & Filter** menu, expand **Condition**, and click **Clear**.

---

## Preview the Listing

You can preview your listing to check your configuration prior to saving. Click **Preview**. This opens a preview listing in a new window with up to 25 records from your _Study_.

You can keep this preview window open while making changes to your listing. To update the preview with your changes, click **Refresh** in the preview window.

---

## Validate & Save

Once you have finished your listing configuration, click **Validate and Save**. First, CDB will check your listing, check, or view for any errors. If there are no errors, CDB will open a dialog for you to define listing properties and save.

Workbench will show a **Warning** icon in the **Listing Builder Navigation** for each step that contains a validation error. You can hover over the icon to view the error message.

- [Screenshot: Validation error with warning icon in the Listing Builder Navigation and error message on hover]

### Listing Builder: Validations (Video)

_Last Updated: 23R3_

This video reviews validations in the Listing Builder.

---

## How to Modify via the Listing Builder

You can use the Listing Builder to modify your listings, checks, and views even after saving. To do so, navigate to the listing, check, or view, and click **Modify**.

- [Screenshot: Modify button in the listing/check/view interface]

**Modify via Listing Builder**: You can only use the Listing Builder to modify listings, checks, and views that you created in the Listing Builder. For any listings created via the CQL Editor, you must use the CQL Editor to modify.

=== END PAGE ===


================================================================================


=== PAGE: Review Listings ===
URL: https://cdmshelp.veeva.com/gr/monitors/cdb/reviewing-data/

## Review Listings

Once a listing is Review Enabled, it becomes a *Review Listing*. In *Review Listings*, users can mark each row as *In Progress*, *Reviewed*, or as having a known discrepancy. These listings facilitate the review of data from within Workbench. You can mark records as reviewed based on and continue reviewing new rows as they are added to the listing.

**Availability**: Clinical DataBase (CDB) is only available to CDB license holders. Contact your Veeva Services representative for details.

---

## Review Statuses

Workbench shows the *Review Status* of each row in the **Review** Column. Rows can have one of the following statuses:

| Status | Description |
|--------|-------------|
| *No Review* | No review has been completed for this row, or the review was cleared. |
| *In Progress* | Review is in progress for this row. |
| *Reviewed* | Review is complete for this row with no known discrepancies. |
| *Known Discrepancy* | A user created a known discrepancy against a data point in this row. |
| *Unreviewed* | A user marked this row as unreviewed. |

**Pinning Columns**: You can pin listing columns, so that you can still see those values when scrolling horizontally.

---

## Enable Review for a Listing

To enable review for a listing:

1. Create a new listing or open an existing one.
2. In the **Listing** menu, select **Properties**.
3. Click **Edit**.
4. Select **Enabled** for **Review**.
5. Click **Save**.

To disable review for a listing, toggle **Review Enable** off. Disabling review removes the review status from all rows and deletes any recorded *Known Discrepancies*.

**Invalid Listings**: You can't edit the properties of a listing that is invalid. To edit the properties, update the listing's CQL statement so that it is valid.

---

## How to Mark a Row as In Progress

You can indicate that a review is in progress by setting a row's status to *In Progress*. For example, a data manager may want to set the review status to *In Progress* after creating a query on that row.

### To mark a single row as *In Progress*:

1. Navigate to **Listings > Review**.
2. Open the *Review Listing*.
3. Locate the row that you want to mark as *In Progress*.
4. In the **Review** column, click to show the **Review Actions**.
5. Click **Mark as In Progress** (update icon).
6. Optional: Enter a **Reason**.
7. Click **Save**.

### To mark multiple rows as *In Progress*:

1. Navigate to **Listings > Review**.
2. Open the *Review Listing*.
3. Locate the rows that you want to mark as *In Progress*.
4. Select the **Checkboxes** for the rows you want to review.
5. Optional: To select all rows on the current page, select the **Select All** checkbox.
6. Click **Set Status**.
7. Select **In Progress**.
8. Optional: Enter a **Reason**.
9. Click **Save**.

---

## How to Review Data

Once review activities are complete, you can mark a row as *Reviewed*. A data manager may mark a row as *Reviewed* once all queries within that row are closed and the record is considered cleaned based on the review listing's objective.

### To review data (single row):

1. Navigate to **Listings > Review**.
2. Open the *Review Listing*.
3. Locate the row that you want to review.
4. In the **Review** column, click to show the **Review Actions**.
5. Click **Mark as Reviewed** (how_to_reg icon) or **Mark as Known Discrepancy** (sync_problem icon).
6. Optional: Enter a **Reason**.
7. Click **Save**.

### To review multiple rows:

1. Navigate to **Listings > Review**.
2. Open the *Review Listing*.
3. Select the **Checkboxes** for the rows you want to review.
4. Optional: To select all rows on the current page, select the **Select All** checkbox.
5. Click **Set Status**.
6. Select a **Status**:
   - Select the **Reviewed** status to set these rows to *Reviewed*.
   - Select **Known Discrepancy** to indicate that these rows have a known discrepancy.
7. Optional: Enter a **Reason**.
8. Click **Save**.

---

## How to Unreview Data

You can mark a row as *Unreviewed* to indicate that it requires new review, for example, if a known discrepancy has been addressed.

### To unreview data (single row):

1. Navigate to **Listings > Review**.
2. Open the *Review Listing*.
3. Locate the row that you want to unreview.
4. In the **Review** column, click to show the **Review Actions**.
5. Click **Mark as Unreviewed** (not_listed_location icon).
6. Optional: Enter a **Reason**.
7. Click **Save**.

Workbench moves the row into the *Unreviewed* status. You or another user can now mark this row as *Reviewed* or as a *Known Discrepancy*.

### To unreview multiple form rows:

1. Navigate to **Listings > Review**.
2. Open the *Review Listing*.
3. Select the **Checkboxes** for the rows you want to unreview.
4. Optional: To select all rows on the current page, select the **Select All** checkbox.
5. Click **Set Status**.
6. Select a **Status**.
7. Optional: Enter a **Reason**.
8. Click **Save**.

Workbench moves the rows into the *Unreviewed* status. You or another user can now mark this row as *Reviewed* or as a *Known Discrepancy*.

---

## Managing Review Changes

Data managers need to know when data in a *Review Listing* has changed after its review status is set. They also need to retain comments related to those changes. The system indicates data changes and retains comments, helping users decide whether to create a new query, reopen an existing one, or take other actions.

A delta icon (triangle) appears for any row with a review status where data has changed. You can dismiss the icon while retaining the current status and comments. You can also filter for records with changes.

### How to Dismiss Data Changes

To dismiss a data change and the delta icon:

1. Navigate to your *Review Listing*.
2. In the **Review** column, click the **Review Status**.
3. Click **X**.
4. Click **Save**.

### With Changes Column

The **Review Dashboard** includes a **With Change (w/Change)** column that displays a count of rows with detected changes. The column includes the statuses: *Reviewed*, *In Progress*, and *Known Discrepancy*. *No Review* and *Unreviewed* statuses do not apply.

Review Listings with changes are considered incomplete in both the Review Dashboard and the Clean Patient Tracker.

---

## Filter by Review Status

You can filter your listing based on the *Review Status*.

To filter your listing by *Review Status*:

1. Hover over the **Review** column header to show the **Sort & Filter** menu (filter_list icon).
2. From the **Sort & Filter** menu, click **Review Filters** to expand that section.
3. Select the **Review Statuses** that you want to include in the listing in the Review Filters section.
4. Apply additional filters as needed.
5. Click **OK**.

---

## Filter by Queries

You can filter your listing based on query statuses or the presence of queries.

To filter with query filters:

1. Hover over the **Review** column header to show the **Sort & Filter** menu (filter_list icon).
2. From the **Sort & Filter** menu, click **Query Filters** to expand that section.
3. Select the **Query Statuses** that you want to include in the listing in the Query Filters section.
4. Apply additional filters as needed.
5. Click **OK**.

---

## Filter by Observation Status

You can filter your review listing by observation status, origin, and assignment.

To filter by *Observation Status*:

1. Hover over the **Review** column header to show the **Sort & Filter** menu (filter_list icon).
2. From the **Sort & Filter** menu, click **Observation Status Filters** to expand that section.
3. Select the **Observation Statuses** that you want to include in the listing.
4. Apply additional filters as needed.
5. Click **OK**.

---

## Export Review Listing to CSV

You can export the *Review Listing* to a CSV file for offline review or use in an external system. When Workbench exports listings, it includes all data shown in the listing, according to the currently applied CQL statement, as well as the following columns:

- Reviewed By
- Reviewed On
- Review Status
- Review Reason
- Review Change Flag

### To generate a CSV file of your listing:

1. Open the listing.
2. From the Listing menu, select **Generate CSV**.
3. Workbench begins a job to create the CSV file. When finished, Workbench shows a notification with a link to download the CSV in the bottom-left corner of the screen. You can click this link to download the CSV file.

Once any user generates a CSV for a public listing, Workbench shows a download link for that CSV in the **Latest Download** column of the Listings page. Click the **Download** icon to download the CSV file.

The system sets the Review Change flag to 'Y' if the record's data changes after it applies its review status. The system bases this on the record's most recently applied review status.

---

## Review Tracking Warnings

When your CQL is valid, but there is a possibility that your review data can get out of sync, CDB displays a **Review Tracking Warning** in the top-right corner.

### Dynamic Results

When a listing's CQL uses a dynamic function, for example, `Today()`, each time the row changes, CDB returns the row's review status back to *No Review*. So, CDB shows the following warning:

"This listing may not have predictable review tracking because results are dynamic."

A dynamic column is a column where the value is dynamically generated, such as a value determined by a CQL formula. In the example below, the `CURDATE()` function results in a dynamic column `cd`:

```
select @HDR, @HDR.Event.Date, @HDR.Site.PI, CURDATE() as `cd` from `EDC`.`adverse_event`
where @Form.Status = 'submitted__v' or @HDR.Event.Status IN ('did_not_occur__v')
```

### Rows Aren't Unique

CDB determines the uniqueness of a row by concatenating all of the values in that row. When there aren't enough columns to uniquely identify a row, CDB shows the following warning:

"This listing may not have predictable review tracking the rows are not unique."

For example, if a *Form* includes two repeating *Item Groups*, with an *Item* that is used in both of those repeating *Item Groups*, if the listing doesn't include other columns to uniquely identify each row, any review that you apply to one row will apply to the other row.

When there are duplicate rows of the same unique key, those rows will share the same review status. For example, if rows 1, 3, 5, and 7 have the same concatenated values, and a user marks row 3 as a having a known discrepancy. After the user refreshes the page, the *Known Discrepancy* is applied to all four rows, even though the total number of known discrepancies is 1.

---

## Modifying Review Listings

You can modify review listings, but modifying a listing will reset the review status of all rows to *No Review*.

To modify a review listing:

1. Navigate to the *Review Listing* you want to modify.
2. Click **Modify**.
3. In the confirmation dialog, click **Yes**. This opens the Listing Builder.
4. Make your changes in the Listing Builder.
5. When finished, click **Validate and Save**.

---

## Review Listing Refresh

Regular refreshes keep *Review Listings* in CDB up-to-date.

In production (PROD) studies, this process happens hourly, integrating newly ingested data and applies any "decorations" that come with those updates. Beyond the hourly refresh, the system also ensures that your *Review Listings* update instantly at two key moments: when you create a new listing or when you enable reviews on an existing one.

In non-production studies (development, test, and training), you must initiate refreshes manually. To refresh, click the **Refresh** button in the header.

CDB displays the time the listing was last refreshed in the top right corner, above the last modified date.

CDB also shows an indicator icon for a listing that is disabled or has a refresh warning next to the last refreshed date.

Review Listings have a low threshold of 30 seconds and a high threshold of 90 seconds to measure how long it takes to generate the snapshot. The following 3 scenarios can occur with respect to these thresholds:

1. **A Review Listing runs below the low threshold**: This is the ideal scenario. CDB will take no action and the snapshot for this *Review Listing* will continue to get generated on an hourly basis.

2. **A Review Listing runs above the high threshold**: CDB will allow the snapshot to generate. CDB will allow snapshot generation above the high threshold for a total of 3 times. After the 3rd run above the high threshold, CDB will disable snapshot generation for future runs. After getting disabled, these review listings will not get refreshed on an hourly basis. However, these listings will always retain review comments and review status from the last successful run.

3. **A Review Listing runs between the low and high threshold**: CDB will allow the snapshot to generate. CDB will allow snapshot generation between the low and high thresholds for a total of 50 times. After the 50th run between low and high threshold, CDB will disable snapshot generation for future runs. After getting disabled, these review listings will not get refreshed on an hourly basis. However, these listings will always retain review comments and review status from the last successful run. If a Review Listing runs below the low threshold after running between the low and high thresholds, then the count will be reset to 0 for this Review Listing.

=== END PAGE ===


================================================================================


=== PAGE: Querying Data ===
URL: https://cdmshelp.veeva.com/gr/monitors/cdb/queries/

## Querying Data

CDB uses queries to track inquiries into entered data (for data _Items_ and _Event Dates_) that is missing, out of range, or otherwise questionable. In both query listings and data listings, you can view queries, respond to any existing queries with a query message, and close any queries that don't require any further action.

In CDB, queries can be system-generated, created manually, or generated via API. System queries are generated by EDC Rules and CDB Checks. Manual queries are generated through the EDC Review tab, the Coder tab, or any CDB Data Listing. For example, the system creates a system query when an entered date is outside of a certain range. Manual queries are those created in data listings by a clinical research associate (CRA), a data manager, or a clinical coder. Note that queries can also be generated through external systems via the CDB Query API or EDC Query API.

Any query-related actions that you perform within CDB automatically appear within Veeva EDC if the query is made on a Veeva EDC data _Item_ or _Event Date_. For example, if you create a query on a Veeva EDC _Item_, _Event Date_, or _Event Method_, within CDB, that query displays on the _Item_ in EDC. Open EDC and third party source queries are not sent to Veeva EDC.

For third party queries, data providers can respond directly in CDB Workbench, or data managers can respond on their behalf. To deliver query listings to a third party data source, you can export the queries and manage collaboration with the third party data provider. When responding to a third party query in CDB, you can also record the response from the third party data provider, and then once the data point is corrected, you can close the query.

**Availability**: Clinical DataBase (CDB) is only available to CDB license holders. Contact your Veeva Services representative for details.

---

## Prerequisites

### Required Permissions

Users with the _CDMS Lead Data Manager_ and _CDMS Data Manager_ standard study roles can perform the actions described below automatically. If your organization uses custom _Study Roles_, your role must grant the permissions listed in the table below.

Users with the _CDB Data Provider_ study role, or roles based on it, must have access assigned to listings by _Source_ from Admin > Users.

| Type | Permission Label | Controls |
|------|------------------|----------|
| Standard Tab | Workbench Tab | Ability to access and use the Data Workbench application, via the **Workbench** tab |
| Functional Permission | Open Query | Ability to create new (open) queries and comment on queries without moving them into the _Answered_ status |
| Functional Permission | Answer Query | Ability to answer queries, moving them into the _Answered_ status. This permission doesn't provide the ability to open queries. |
| Functional Permission | Answer 3rd Party Queries | Ability to answer queries on third party data items in Workbench |
| Functional Permission | View Selected CDB Query Listings | Ability to view selected query listings (selected in Workbench > Admin > Users) in CDB |
| Functional Permission | View All CDB Query Listings | Ability to view all query listings |
| Functional Permission | Close Query | Ability to close queries |
| Functional Permission | View Casebook | Ability to view information about and from subject _Casebooks_ (for reports, dashboards, and CDB) |
| Functional Permission | API Access | Ability to access and use the Vault EDC API. (This permission is also required to use CDB.) |

If your _Study_ contains restricted data, you must have the _Restricted Data Access_ permission to view it.

Learn more about Study Roles.

---

## Viewing Queries in Workbench

To view queries in CDB Workbench, select a _Study_, and then navigate to the **Queries** page, either using the **Study** menu or the **Navigation Drawer**. This opens the Queries page on the **Core** tab.

- [Screenshot: Queries from the Navigation Drawer]
- [Screenshot: Queries from the Study menu]

By default, Workbench includes this set of query listings for each _Source_ in your study. For example, if your study has two sources, EDC and Labs, Workbench generates two sets of listings and labels them with the source name.

- **Closed Queries**: Lists all _Queries_ in the _Closed_ status from this data source in your _Study_
- **Outstanding Queries**: Lists all _Queries_ in the _Open_ or _Answered_ statuses from this data source in your _Study_
- **Query Messages**: Lists all _Queries_ from this data source in your _Study_

- [Screenshot: Core query listings showing Closed Queries, Outstanding Queries, and Query Messages]

While you can edit the CQL statement for a query listing, Workbench doesn't allow you to save those changes in the current release. For this reason, no listings display in Queries > Public or Queries > Private.

### Sorting the Query Listing

In both the Outstanding and Closed subtabs, you can sort the query listing.

To sort the query listing:

1. Hover over the column header for the column you want to sort by.
2. Click **Sort** (filter_list) to open the **Sort** menu.
3. Select **Ascending** or **Descending**.
   - [Screenshot: Sort menu for the query listing]
4. Click **OK**.

If a column already has a sort order applied, Workbench shows the **Sort** icon (for ascending or for descending). You can click these in the Column Header to change or remove the sort order.

To reset (remove) the sort order, open the **Sort** menu and click **Reset**.

### Queries in the Cell Details Panel

You can also work with individual queries from listings in the Cell Details panel. To open the Cell Details panel, click the **Cell** you want to view in the listing's datasheet. To close the panel, click **Close** or click the **Cell** a second time.

You can drag the top edge of the Cell Details panel to resize it, or click **Pop Out** to open it in a new window.

- [Screenshot/GIF: Clicking a cell to open a query in the Cell Details panel]

---

## Query Statuses

Queries in Veeva EDC have three (3) statuses: _Open_, _Answered_, and _Closed_. These statuses indicate which actions have been taken and what still needs to occur on a query.

Responding to a query from Workbench moves a query into the _Open_ status.

| Status | Meaning |
|--------|---------|
| _Open_ | _Open_ indicates that a query has not been addressed. This is the status assigned to all newly created queries. |
| _Answered_ | _Answered_ indicates that a query has been addressed. For example, the site has responded with the reason that the queried value is out of range. |
| _Closed_ | _Closed_ indicates that a query requires no further action or discussion. A CRA or data manager can reopen a closed query in Veeva EDC if needed. |
| _Reopened_ | _Reopened_ indicates that a query has been reopened. Queries can be reopened if they require additional action or discussion. |

### Syncing Query Statuses with EDC

The system updates the _Query Status_ of a query to match EDC whenever you click to view that query in Workbench's **Query Details** panel. The system also updates queries and imports any newly created queries from EDC during the _Workbench Export_ job and subsequent import in Workbench, which typically runs each night.

If you have an open query in Workbench, and a Veeva EDC user has answered the query since the last time you viewed that query in the **Query Details** panel (but before the next import run), Workbench updates the query's status to _Answered_ when you view that query's details in Workbench.

---

## Quick Queries

A quick query is a standardized message that can be used by data managers when creating queries. Quick queries simplify the querying process by offering a streamlined option to confirm data values as entered while still allowing for custom messages. Quick queries support both individual and batch manual query creation and automated creation with CDB Checks.

A standard quick query type, _Confirm Value_, is available automatically. You can also define custom quick queries on a listing-by-listing basis. This is available for review listings and public listings.

### To create a listing-defined quick query:

1. Navigate to your listing.
2. From the **Listing** menu, select **Properties**.
   - [Screenshot: Listing menu showing Properties option]
3. Click **Queries** to open the listing's Query properties. The **Properties** dialog opens by default to General properties.
   - [Screenshot: Listing properties dialog showing Queries section]
4. Click **Edit**.
   - [Screenshot: Listing properties queries in view mode]
5. Select a column to **Query On**. When opening queries in this column, users will be able to select **Listing Defined** and use the listing's quick query.
6. Enter a **Message**. This will be used as the query message text. You can include column values in your query message. Select a **Column** from the **Insert column data** drop-down menu to insert a token for that column value. When a user opens a query, Workbench will insert that column's value in place of the token for the query message.
   - [Screenshot: Listing defined query in progress with column token insertion]

When a listing has a **Listing Defined Query**, Workbench displays the **Listing Defined Query** icon in the listing's header.

- [Screenshot: Listing defined query icon in the listing header]

---

## Opening a Query

You can create two types of queries: quick queries (confirm value or listing defined) or custom queries. The custom option allows you to enter custom text, while quick queries provide a standardized message. You can also add custom text to the quick query standardized message.

### To open a single query:

1. Navigate to the listing.
2. Click the **Cell** where you want to open a query.
3. Click **Create Query** in the **Cell Details** panel.
4. Choose the **Query Type** (**Custom**, **Confirm Value**, or, if available, **Listing Defined**).
   - [Screenshot: Quick query type selection showing Custom, Confirm Value, and Listing Defined options]
5. For the **Custom** query type, enter the message in the text field. For the **Confirm Value** or **Listing Defined** query types, you can leave the standardized message unchanged or edit the text.
6. You can include column values in your query message. Select a **Column** from the **Insert column data** drop-down menu to insert a token for that column. You can include multiple tokens in one query message. Workbench will dynamically insert that column's value in place of the token for the query message.
   - [Screenshot: Create query token list showing available columns]
7. Click **Save**.

### To open queries in a batch action:

1. Navigate to the listing.
2. Select the **Checkboxes** for the rows you want to query.
3. Optional: To select all rows on the current page, select the **Select All** checkbox.
4. Click the **Queries** dropdown and select **Create**.
5. From the **Create Query on** dropdown menu in the **Cell Details** panel, select the column that you want to create a query on.
6. Choose the **Query Type** (**Custom**, **Confirm Value**, or, if available, **Listing Defined**).
   - [Screenshot: Open query batch interface]
7. For the **Custom** query type, enter the message in the text field. For the **Confirm Value** or **Listing Defined** query types, you can leave the standardized message unchanged or edit the text.
8. You can include column values in your query message. Select a **Column** from the **Insert column data** drop-down menu to insert a token for that column. You can include multiple tokens in one query message. Workbench will dynamically insert that column's value in place of the token for the query message.
9. Click **Submit**.

Use CDB Checks to automatically create and close queries based on a defined set of criteria.

---

## Responding to a Query

You can respond to queries on EDC and third party data with a comment. Note that you can't respond to queries when the related data _Item_ or _Event Date_ is locked. Your response then displays in the Query Details and Cell Details panel, as well as the Last Message column of the query listing. Query messages are displayed in chronological order, from oldest to newest.

**Query Status**: When a user with Open Query permission responds to a query, the query status updates to _Open_. If a user only has the Answer Query permission (i.e., not Open Query permission), the query status is set to _Answered_. In other words, responses from Data Managers always set the query status to _Open_, while only responses from Site users set the query status to _Answered_.

### From a Query Listing

To respond to a query:

1. Navigate to the listing.
2. Click a **Query** to view it in the **Query Details** panel.
   - [Screenshot: Query Details panel showing an open query]
3. Enter your query response.
4. Click **Reply**.
   - [Screenshot: Reply button]

The system adds your query message to the query.

### From the Cell Details Panel

To respond to a query:

1. Navigate to the listing.
2. Click the **Cell** for the _Item_ containing the query.
3. Enter a comment.
4. Click **Reply**.
   - [Screenshot: Reply button]

The system adds your query message to the query.

### Respond to Multiple Queries

You can respond to multiple queries with the same message in one action from a query listing.

1. Navigate to a query listing.
2. Select the **Checkboxes** for the rows containing queries that you want to respond to.
3. Optional: To select all rows on the current page, select the **Select All** checkbox.
   - [Screenshot: Select All checkbox]
4. Click **Reply Query**.
   - [Screenshot: Reply Query Button]
5. Enter a comment.
   - [Screenshot: Enter a comment in reply query dialog]
6. Click **Save**.

---

## Closing a Query

Once a system or manual query is resolved, you can close queries on EDC and third party data. Note that you can't close a query when the related data _Item_ or _Event Date_ is locked.

The system can automatically close queries created by EDC Rules or CDB Checks based on a defined set of criteria.

### From a Query Listing

To close a query:

1. Navigate to your _Study_ in **Queries > Core**.
2. Click a **Query** to view it in the **Query Details** panel.
   - [Screenshot: Query Details panel showing open query]
3. Optional: Enter a comment.
4. Click **Close**.
   - [Screenshot: Close button]

### From the Cell Details Panel

To close a query:

1. Navigate to the listing.
2. Click the **Cell** for the _Item_ on which you want to close a query.
3. Optional: Enter a comment.
4. Click **Close**.
   - [Screenshot: Close button]

### Close Multiple Queries

You can close multiple queries in a batch action from query listings.

#### To close multiple queries from a query listing:

1. Navigate to the listing.
2. Select the **Checkboxes** for the rows containing queries you want to close.
3. Optional: To select all rows on the current page, select the **Select All** checkbox.
   - [Screenshot: Select All checkbox]
4. Click **Close Query**.
   - [Screenshot: Close Query button]
5. Optional: Enter a comment.
   - [Screenshot: Enter a comment in close query dialog]
6. Click **Save**.

#### To close multiple queries from a data listing:

1. Navigate to the listing.
2. Select the **Checkboxes** for the rows containing queries you want to close.
3. Optional: To select all rows on the current page, select the **Select All** checkbox.
   - [Screenshot: Select All checkbox]
4. Click **Close Query**. This opens the **Close Query** panel.
   - [Screenshot: Close Query button on data listing]
5. For **Close Query on**, select either the **Event Date** or the **Item** that you want to close queries on.
   - [Screenshot: Close Query on dropdown showing Event Date and Item options]
6. Optional: Enter a query message in **Message Details**.
   - [Screenshot: Close query comment field]
7. Click **Close**.

**Outstanding Queries**: The **Outstanding** queries listing shows all queries in the _Open_ or _Answered_ statuses. Closing a query moves it from the **Outstanding** queries listing to the **Closed** queries listing. Refresh the page to see this change. Closing a query also removes any query-related cell highlighting from listings referencing the _Item_ or _Event Date_.

---

## System Queries

Veeva EDC runs a check and creates a system query on any item value that is out of a defined range. That range is defined during study design.

The following system query types are defined automatically:

- **Required**: When creating an _Item Definition_, a study designer can choose to mark a field as required. If this field is left empty when a form is submitted, the system creates a system query ("This field is required.").
- **Range**: When creating an _Item Definition_, a study designer can define a range for a field value. If the entered value is outside of that range, the system creates a system query ("Value is out of range."). Note that this query type is only for numeric values, not dates.
- **Future Date**: When creating an _Item Definition_, a study designer can disallow future dates. If a user enters a future date, the system creates a system query ("Future dates are not allowed.").
- **Future Date (Event Dates)**: When creating an _Event Definition_, a study designer can indicate that future dates aren't allowed. The system can then create a system query on any _Event Date_ that is later than the current date when entered.
- **Out of Window (Event Dates)**: When creating an _Event Definition_, a study designer can create a window of allowed dates for an _Event_. If configured, the system can create a system query any time an _Event Date_ falls outside of this window.

Note that Veeva EDC does not create queries on disabled _Items_.

Study designers can define additional data validation rules in Studio. Based on those rules, Veeva EDC can create additional system-generated queries.

---

## Exporting Queries

You can export all outstanding or closed queries in your study as a CSV file for documentation and external review. The CSV file contains the same columns as the query listing, and any sorting or filters you apply in the listing also apply to the exported list.

To export queries:

1. Navigate to the **Queries** page for your _Study_.
2. Click the **Title** of the query listing you want to export.
3. From the **Queries** menu, select **Generate CSV**.
   - [Screenshot: Generate CSV option in queries menu]
4. In the **CSV generated successfully** notification, click **CSV generated** to download the CSV file.
   - [Screenshot: Link to download generated CSV notification]

---

## External Queries

External vendors such as JReview, can specify query source information when opening, answering, or performing other query actions. The query source information is ingested into CDB from EDC using the Query API. This data appears in CDB's `OriginSystem` and `OriginID` fields:

- **Source System Name**: The name of the system that added the query from outside of EDC
  - Referred to as Origination System (`OriginSystem`) in CDB
- **Source ID**: Unique identifier from the source of the query
  - Referred to as Origination ID (`OriginID`) in CDB

The `OriginSystem` field is limited to 100 characters when set through the CDB Open Query API. Query source changes are visible in CDB Query Listings and @QRY properties in CQL.

---

## Query Metrics

The **Query Metrics** page provides insights into query generation sources, their overall impact, and counts of queries by site and third party data providers.

### Accessing Query Metrics

**Query Metrics** can be accessed from the main **Queries** page by clicking the Grid View. The Grid View icon is located in the right-hand corner of the page. Query Metrics refresh daily on demand, but only once per 24-hour period.

- [Screenshot: Query metrics navigation showing Grid View icon]

#### Interacting with the Chart

You can filter the chart data by selecting or deselecting labels and wedges. When filtering, percentages are updated, the total number of queries remains the same. Deselected legends turn gray, and the corresponding wedges are removed from the chart.

Note that the filters in the **Total Queries Generated** chart are specific to either the inner or outer circle, and do not filter the entire chart.

### Total Queries Generated Chart

The **Total Queries Generated** chart includes all generated queries: open, answered, and closed, from both EDC and 3PD data. The chart consists of a legend, an inner circle, and an outer circle. The inner circle includes three pie wedges that show the distribution of query generation sources. The outer circle shows the distribution of granular generation sources.

#### Query Generation Sources

**EDC Triggers**: Edit checks defined for lab panels are categorized as _triggers_ in EDC. CDB ingests and displays these categories as described in EDC (i.e., as _triggers_).

Queries are generated using three methods:

- **Manual**: Queries that are manually created by users (EDC and CDB).
- **Clinical Data system-generated** (labeled _System_ in the chart): Queries that are automatically generated by CDB Checks, EDC Rules, or EDC Triggers. For example, the system may create a query if a field is left empty when a form is submitted.
- **External**: Queries that are generated from external systems via the CDB and EDC APIs.

- [Screenshot: Query metrics chart with tooltip showing query distribution]

The percentage of each source type is represented by a pie wedge in the inner circle. Percentages are calculated using the following formula:

**Queries = (Wedge Query Total / All Selected Wedge Query Total) * 100**

The outer circle displays granular generation sources and their distribution.

Granular generation sources are categorized as follows:

- Clinical Data system-generated:
  - EDC Rules
  - EDC Triggers
  - CDB Checks
- Clinical Data manually-generated:
  - EDC Manual
  - CDB Manual
- Externally-generated:
  - External systems

#### Tooltip

Tooltips are available for both the inner and outer circles. When you hover over a wedge, the tooltip displays information such as totals and re-query data for the active wedge.

#### Re-querying

Re-querying involves multiple rounds of discussion across query teams. For example, re-querying can occur when a data manager needs to revisit a query because the original query's context has changed or more clarification is needed.

The re-query percentage is displayed in the tooltip of a selected wedge and based on a set of logical principles (see below).

In the **Total Queries Generated** chart, re-querying percentages apply the following logic:

| Source Type | Logic |
|-------------|-------|
| Manual & External Queries | Queries with more than one open query message. |
| System-generated Queries: EDC Rules, CDB Checks & EDC Triggers | 1. Queries with more than one query generated by the same source. For example, multiple queries on the same Item or Event Date. 2. Queries with more than one open query message. |

The re-query percentage of an individual wedge is calculated using the following formula:

**Re-queries = (Wedge Requery Total / All Selected Wedge Requery Total) * 100**

#### Labels

The following charts provide explanations for each label in the legend.

**Labels and their corresponding CDB and EDC fields:**

| Label | Total Query Count (CDB Fields) | EDC Fields |
|-------|-------------------------------|-----------|
| External | source_type = external__v | source_type = external__v |
| External Source (EXT SYS in the sample image) | source_type = external__v. Grouped by each unique external source. | source_type = external__v |
| System | CDB @QRY.Category = System and source_type <> external__v | If manual__v = Yes, then @QRY.Category is populated with Manual. If Manual_V = No, then @QRY.Category is set to System. |
| EDC Rules | CDB @QRY.Category = System and source_type <> external__v and @QRY.RuleDef is NOT Null | rule_def__v |
| EDC Triggers | CDB @QRY.Category = System and source_type <> external__v and @QRY.TriggerID is NOT Null | trigger_qualifier__v |

**Labels and their corresponding CDB fields:**

| Label | Total Query Count (CDB Fields) |
|-------|-------------------------------|
| Manual | CDB @QRY.Category = Manual and source_type <> external__v |
| CDB Checks | @QRY.Category = System and source_type <> external__v and @QRY.OriginName is NOT Null |
| CDB Manual | @QRY.Category = Manual and source_type <> external__v and @QRY.OriginName is NOT Null |
| EDC Manual | @QRY.Category = Manual and source_type <> external__v and @QRY.OriginName is Null |

### Closed Queries by Origin Chart

The Closed Queries by Origin chart provides an overview of the top 10 lowest-performing queries for each generation category:

- EDC Rules
- CDB Checks
- CDB Manual
- External Systems

Performance is based on the number of queries closed without a data change. Rows with the highest number of queries closed without a data change comprise the top 10 rankings.

- [Screenshot: Closed Queries by Origin chart showing horizontal bars with color coding]

The chart legend labels indicate the generation category and whether the queries were closed with or without a data change. The generation categories are represented by horizontal bars in the chart, with corresponding colors.

Only closed queries are included in the Closed Queries by Origin chart.

When hovering over a bar, a tooltip appears with the following data:

- The number of queries closed without a data change
- The percentage of queries closed without a data change
- The number of queries closed with a data change

- [Screenshot: Tooltip showing query closed with/without data change details]

### Queries By Site / Data Provider Chart

The Queries By Site / Data Provider chart shows the total number of queries by source (bar chart) and the average query age (overlaid line graph). The Y-axis represents the total number of queries, and the X-axis displays the source (either `Site Name` or `Source.Form`). A superimposed line graph shows the average query age for each Site or Data Provider. Queries with all status types, _Open_, _Answered_ and _Closed_, are displayed in the chart.

- [Screenshot: Queries by Site/Data Provider chart with bars and line overlay]

The chart legend labels indicate the color-coded query source categories, represented by vertical bars in the chart. The source categories are as follows:

- System
- Data Management (DM)
- Clinical
- Coder
- Safety
- Unassigned
- External

When hovering over a data point, a tooltip appears with the following data:

- Site or Data Provider
- Number of queries
- Average query age
- Re-querying percentage

=== END PAGE ===


================================================================================


=== PAGE: Managing Observations ===
URL: https://cdmshelp.veeva.com/gr/monitors/cdb/observations/

## Managing Observations

Observations allow data managers to collaborate with colleagues before generating queries. You can create observations on Form Items and single-function Form Items and Event Dates, using EDC or third-party data. These observations are visible across all listings where the data appears -- including Core, Review, and Custom listings. An observation decoration indicates when cells contain associated Open or Pending observations.

**Availability**: Clinical DataBase (CDB) is only available to CDB license holders. Contact your Veeva Services representative for details.

---

## Prerequisites

### Required Permissions

Users with the _CDMS Lead Data Manager_ and _CDMS Data Manager_ standard study roles can perform the actions described below automatically. If your organization uses custom _Study Roles_, your role must grant the permissions listed in the table below.

Users with the _CDB Data Provider_ study role, or roles based on it, must have access assigned to listings by _Source_ from Admin > Users.

| Type | Permission Label | Controls |
|------|------------------|----------|
| Standard Tab / Functional Permission | Workbench Tab | Ability to access and use the Data Workbench application, via the **Workbench** tab |
| Functional Permission | API Access | Ability to access and use the Vault EDC API. (This permission is also required to use CDB.) |
| Functional Permission | Create Observation | Ability to create new observations |
| Functional Permission | View Observation | Ability to view observations |
| Functional Permission | Close Observation | Ability to close observations |
| Functional Permission | Reply Observation | Ability to reply to observations and set their status as pending and/or open |

If your _Study_ contains restricted data, you must have the _Restricted Data Access_ permission to view it.

Learn more about Study Roles.

---

## Viewing Observations in Workbench

You can view all observations for your study through the Observations page. To access, select a Study from the Studies page, and then open the Observations page via the Navigation Drawer or the Study menu.

### Observation Details Panel

Click an observation to view it in the Observation Details panel. Click Close (x) or click the observation again to close it. You can drag the top edge of the Observation Details panel to resize it. Click the Origin field link to navigate to the originating listing.

### Summary Links

Listings with observations display summary links near the top of the listing. These summary links are grouped by status: Open, Pending, and Closed. Clicking a summary link filters the listing to show only observations from that specific listing.

---

## Observation Statuses

Observations have the following statuses:

| Status | Decoration | Meaning |
|--------|-----------|---------|
| Open | Blue Triangle | Indicates that an observation has not been addressed. This is the status assigned to all newly created observations. |
| Pending | Orange Triangle (Filled) | Indicates that an observation has received a response. |
| Open & Pending | Orange Triangle with Blue Outline | Indicates that both Open and Pending observations exist on the same cell/row. This is not a single status but a visual indicator of both statuses present. |
| Closed | No decoration | Indicates that an observation requires no further action or discussion. |

Outstanding observations have Open or Pending status. Closed observations show no decorations but remain visible in the details panel.

---

## Observation Decorations

Decorations appear at both the row level and the cell level.

- **Row-level decorations** appear in the Review column.
- **Tooltips** display when hovering over decorations if the record contains at least one open, pending, or outstanding observation.
- **Cell-level decorations** appear on cells linked to observations.
- **Closed observation decorations** don't display, but closed observations remain visible in the details panel.

---

## Creating Observations

### Individual Creation Process:

1. Navigate to the listing.
2. Click the cell where you want to create an observation.
3. From the Observations tab, click **Create Observation**.
4. Choose a category: **Mismatch**, **Out of Range**, or **Unexpected**.
5. Enter observation details.
6. Click **Save**.

### Batch Creation Process:

1. Navigate to the listing.
2. Click **Observations** in the upper-right navigation bar.
3. Choose a category (displayed above listings): **Mismatch**, **Out of Range**, or **Unexpected**.
4. Click multiple cells to select them.
5. Click **Apply**.
6. Enter observation details.
7. Click **Submit**.

**Restriction**: You can't create, respond to, or close observations on locked Form Items or Event Dates.

---

## Assigning Observations

Users with View All Listings and View Observations permissions can be assigned to observations.

To assign an observation:

1. Click the row containing the observation.
2. From the Observation Details panel, click **Reply** > **Assign**.
3. Select a user from the **Assign** dropdown.
4. Enter a message in the **Message** field.
5. Click **Save**.

---

## Responding to Observations

To respond to an observation:

1. Navigate to the listing.
2. Click the cell containing the observation.
3. Click **Reply**.
4. Optional: Set the status to **Open** or **Pending**.
5. Enter a message.
6. Click **Save**.

---

## Closing Observations

### Individual Closure:

1. Navigate to the listing.
2. Click the cell containing the observation.
3. Click **Close**.
4. Optional: Enter a message.
5. Click **Save**.

### Batch Closure:

1. Navigate to the listing.
2. Click the cells containing the observations you want to close.
3. Click **Close**.
4. Optional: Enter a message.
5. Click **Save**.

Observations can be closed from Open or Pending status.

---

## Exporting Observations

You can export all observations and messages as a CSV file.

To export observations:

1. Navigate to the **Observations** page for your Study.
2. Click the title of the observation listing you want to export.
3. From the **Observations** menu, select **Generate CSV**.
4. Refresh the page and click the **Download CSV** icon at the top right.

The CSV file contains the same columns as the observation listing. Any sorting or filters you apply in the listing also apply to the exported list.

=== END PAGE ===


================================================================================


=== PAGE: Automating Queries & Protocol Deviations with Checks ===
URL: https://cdmshelp.veeva.com/gr/monitors/cdb/checks/

## Automating Queries & Protocol Deviations with Checks

CDB includes Checks, which help automate the cleaning process, monitor it, and adjust it as necessary, enabling data managers to focus on discrepancies that truly need detailed review. Checks, like rules in Veeva EDC, automate the cleaning process for the most repeatable discrepancies. Each Check can generate queries on form Items or Event Dates that meet the check's criteria. The check can automatically close queries once the associated data no longer meets the check's criteria. Checks can also create Protocol Deviations on Subjects, Events, Forms, and Items.

---

## Prerequisites

### Required Permissions

Users with the standard CDMS Data Manager and CDMS Lead Data Manager study roles can perform the actions described below by default. If your organization uses custom roles, your role must grant the following permissions:

| Type | Permission Label | Controls |
|------|-----------------|----------|
| Standard Tab | Workbench Tab | Ability to access and use the Data Workbench application, via the Workbench tab |
| Functional Permission | Browse View | Ability to access the Views tab within Workbench and browse Views. Ability to save a View as a Check |
| Functional Permission | Create Listing | Ability to create private listings (includes public listings, export listings, and check listings when combined with the Public Access permission) |
| Functional Permission | Modify Listing | Ability to edit the CQL statement and properties of private listings (includes public listings, export listings, and check listings when combined with the Public Access permission) |
| Functional Permission | Delete Listing | Ability to delete a public listing or check |
| Functional Permission | Public Access | Ability to create or modify a public listing, when combined with the Create Listing and Modify Listing permissions |
| Functional Permission | Generate CSV | Ability to generate a CSV for a listing, view, or check |
| Functional Permission | Edit CQL | Ability to edit the CQL statement for a listing in the CQL Editor |
| Functional Permission | Manage Deployments | Ability to create and manage study Environments and deploy Studies from EDC Tools, manage and deploy vault-level configuration from Tools > System Tools, manage and deploy listings, checks, and views in CDB, and enter License Keys |

If your Study contains restricted data, you must have the Restricted Data Access permission to view it.

Learn more about Study Roles.

---

## Accessing Checks

You can access the Checks page from either the **Study** menu on the Studies page or from the **Navigation Drawer** after you've selected a Study.

- [Screenshot: Study menu]
- [Screenshot: Navigation drawer showing checks link]

This opens the Checks page. This page has two (2) tabs: **Automated** and **Undefined**.

- [Screenshot: Tabs showing Automated and Undefined]

**Automated** lists Checks that have an automated query action defined. **Undefined** lists Checks that don't yet have an automated query action defined.

### Checks List Columns

The Checks page has a list of all Checks for a Study. This list has the following columns:

| Column | Description |
|--------|-------------|
| Title | The Title of the check. |
| Action | The Item or Event Date that the query action runs against. |
| Last Run | The date and time the check was last run. |
| Run Status | The status of the check's most recent run. |
| Category | The Category assigned to the check. |
| Objective | The Objective of the check. |
| Source | The Sources referenced by the check's CQL statement. |
| Created | The date and time the check was created. |
| Created By | The user name of the user who created the check. |
| Modified | The date and time the check was last modified. |
| Modified By | The user name of the user who last modified the check. |
| Last Uploaded | The date and time the Study was last imported into CDB. |
| Latest Download | The link to download the last generated CSV of the check listing. |
| Forms | This column lists each Form referenced by the check. |
| Views | This column lists each View referenced by the check. If the check doesn't reference any Views, this column is blank. |

### How to Open a Check

From either tab within the Checks page, you can click a check's Title to open the Check.

You can also open a Check from the Check menu:

1. Navigate to Checks for your Study.
2. Locate the Check that you want to open in the list.
3. Hover over the Title to show the Check menu.
   - [Screenshot: Check menu]
4. From the Check menu, select **Open**.
   - [Screenshot: Open action]

### Search for a Check

You can search for a specific check, using the Title, Category, Objective, Description, and Source columns. This search uses "contains".

To search:

1. Navigate to your Study in Workbench.
2. In the top navigation bar, click **Search**.
   - [Screenshot: Search button]
3. By default, Workbench searches across all object types. You can select and clear checkboxes in the **Type** drop-down to change which objects Workbench is searching.
   - [Screenshot: Search select objects dropdown]
4. Select the **Column** to search. The default is Title.
5. Enter your **Search Text**.
6. Click **Search** or press Enter to search.
7. Click the check Title in the **Results** section to open it.

Workbench shows your search results in the Results section of the Search panel.

Click **Close** to close the Search panel.

### Sort & Filter

You can sort and filter the Checks page by the available columns.

If a column already has a sort or filter applied, Workbench shows the Sort icon (for ascending or for descending) and the Filter icon (filter_list). You can click these in the Column Header to edit the sort or filter. You can also sort and filter columns that don't already have a sort and filter.

#### How to Sort

To sort the Checks page:

1. Navigate to the Checks page for your Study.
2. Locate the column you want to sort by.
3. In that column, hover to show the **Sort & Filter** button.
4. Click **Sort & Filter** (filter_list).
5. Click to expand **Sort by**.
6. Select **Ascending** or **Descending** for the sort order.

#### How to Filter

To filter the Checks page:

1. Navigate to the Checks page for your Study.
2. Locate the column you want to sort by.
3. In that column, hover to show the **Sort & Filter** button.
4. Click **Sort & Filter** (filter_list).
5. Click to expand **Condition**.
6. Select an **Operator**. Workbench uses the entered Value and chosen Operator to compare the values within the column. Learn more about the available comparison operators in the CQL Reference.
7. If required, enter a **Value** compare values against. Note that you can only use a static value and not a function. For dates, use the YYYY-MM-DD format or use the calendar picker.
8. You can also filter by comparisons. After selecting an Operator, click **Compare**. Then, you can select from the available columns.
   - [Screenshot: Compare button]
   - [Screenshot: Filtered by comparison]
9. Click **OK**.

#### How to Reset a Filter

To reset (remove) a filter from a column, open the Sort & Filter menu and click **Clear**.

### Hide Check Columns

You can hide and show columns as needed without removing them from your check using the Hide Columns option.

This setting persists across the object and Study until you unhide the columns.

CDB represents hidden columns with an orange, dotted line. CDB shows one dotted line for each set of hidden columns (columns next to each other that are all hidden).

To hide a column:

1. Navigate to your check.
2. Hover over the Column Header to show the Sort & Filter menu (filter_list).
3. Click **Hide Column**.
   - [Screenshot: Hide show columns option]
4. CDB hides the column. Hidden columns are indicated by a dotted orange line. Click **Unhide Columns** to show all hidden columns.

### Show the CQL for a Check

To show the CQL for a check:

1. Navigate to Checks for your Study.
2. Locate the Check that you want to view in the list.
3. Hover over the Title to show the Check menu.
4. From the Check menu, select **Show CQL**.
   - [Screenshot: Show CQL action]
5. CDB opens the CQL statement in a new dialog. When finished, click **Close**.

---

## Favorite Checks

You can mark checks as favorites to easily access them later from the Favorites menu.

To mark a check as a favorite:

1. Navigate to the check that you want to favorite.
2. Click **Add to Favorites**.
   - [Screenshot: Mark as favorite]
3. You can now access it from the **Favorites** menu.

To remove it from your favorites, click **Remove from Favorites**, or click **Remove** for it in the Favorites menu.

- [Screenshot: Remove from favorites]

To access your favorites, click to open the **Favorites** menu in the top navigation bar after selecting a Study.

- [Screenshot: Favorites menu]

You can click the linked Object Name to open that check.

- [Screenshot: Open a favorite]

You can filter the list of objects by type.

- [Screenshot: Filter favorites by type]

---

## Create a Check

1. Navigate to your Study in Workbench.
2. From the **Create New** menu, select **Check**.
3. Drag and drop Properties from **Available Properties** to **Selected Properties** to add them to your check. You can drag a group of properties, or click Expand to choose individual properties.
4. Click **Remove** to remove a property from your check.
5. Click **Items** in the left-hand Listing Builder menu.
6. Drag and drop Forms from Available Properties to Selected Properties to add them to your check. You can drag an entire Form, or click Expand to choose individual Items on that Form.
7. Click **Remove** to remove an item from your check.
8. Click **Arrange** in the left-hand Listing Builder menu.
9. Drag and drop properties, forms, and items to reorder them.
10. Click **Rows** in the left-hand Listing Builder menu.
11. Select a **Row Structure**:
    - **By Subject**: This option attempts to display data from multiple forms across events in a single row for the subject, independent of the study schedule, and displays all data where subjects match across events. Any selected schedule-related fields, such as Event Date or Event Name are set to null in the listing.
    - **By Schedule**: This option displays form data from different events on separate rows. We recommend this option if schedule-related fields are required. This is the default option for all core listings.
12. Click **Columns** in the left-hand Listing Builder menu.
13. Select a **Column Structure**:
    - **Wide (Side by Side)**: With this option, each column represents a single unique item or item property.
    - **Stacked (Union)**: With this option, each column can contain multiple items or item properties stacked together, where the user can include up to five (5) items and/or item properties per column.
14. Click **Aliases** in the left-hand Listing Builder menu.
15. Enter a **Column Alias** for any columns that you want to use non-default headers.
16. Click **Sort & Filter** in the left-hand Listing Builder menu.
17. Use the Sort & Filter menu to apply sort orders and filters to any columns.
18. Optional: Click **Preview** to preview your check.
19. Click **Validate and Save**.
20. Enter a **Title** for your check. Note that this Title must be unique within your Study.
21. Enter a **Short Title**.
22. Choose a **Category** from your check.
23. Optional: To create a new category, clear the Category field's text and enter your category name. If a category with the same name doesn't already exist, press Enter or select **Add Category** from the drop-down.
24. Enter a **Description**.
25. Enter an **Objective**.
26. Click **Save**. Workbench saves your check and opens it.

---

## Create a Check from an Existing Listing, View, or Check

You create Checks by saving a listing, view, or another check as a Check. That listing's CQL statement is used as the criteria for which records to capture and open queries against.

To create a check:

1. Navigate to the Listing or View that you want to use to create your check.
2. From the Listing or View menu, select **Save As > Check**.
   - [Screenshot: Save as check option]
3. Enter a **Title**.
4. Enter a **Short Title**.
5. Select a **Category**. The default category is Check.
6. Optional: To create a new category, clear the Category field's text and enter your category name. If a category with the same name doesn't already exist, press Enter or select **Add Category** from the drop-down.
   - [Screenshot: New category creation]
7. Optional: Enter an **Objective** and **Description**.
8. Click **Save**.

### Copy Checks with Save As

You can also create a Check based on another check using Save As. This doesn't copy the query action. So, this is useful when you want to use the same check CQL to open queries against multiple items or event dates.

To create a Check based on another check:

1. Navigate to Checks for your Study.
2. Locate the Check you want to copy in the list.
3. From the Check menu, select **Save As**.
4. Update the Properties to the values you want for the new Check.
5. Click **Save**.

---

## Edit a Check

You can edit Checks. When you save your changes, if a row no longer meets the check's criteria, CDB will close the queries associated with that row. See below for details about editing the query action associated with the check.

If you created your check in the Listing Builder, you can edit it with the Listing Builder or by modifying its CQL statement in the CQL Editor. Otherwise, you can only edit the check's CQL or its properties.

### To modify a check in the Listing Builder:

1. Navigate to your Study in Workbench.
2. Open the Checks page from either the Study menu or the Navigation Drawer.
3. Locate the listing you want to edit.
4. Click the listing's Title to open it.
5. From the Actions menu, select **Modify**.
   - [Screenshot: Modify action]
6. Make your changes.
7. Optional: Click **Preview** to preview your listing. This opens a preview of your listing in a new window.
8. Click **Validate and Save**.

### To edit the check's properties:

1. Navigate to Checks for your Study.
2. Click the Title of the check you want to edit to open it.
3. From the Check menu, select **Properties**.
   - [Screenshot: Properties action]
4. Make the required changes.
5. Click **Save**.

### To edit the check's CQL statement:

1. Navigate to Checks for your Study.
2. Click the Title of the check you want to edit to open it.
3. From the Actions menu, select **CQL Editor**.
   - [Screenshot: CQL Editor action]
4. Make the required changes.
5. Click **Apply**.

---

## Delete a Check

You can delete checks, but note that doing so closes all outstanding queries created by the check.

To delete a Check:

1. Navigate to Checks for your Study.
2. Locate the Check you want to delete in the list.
3. Hover over the Title to show the Check menu.
4. From the Check menu, select **Delete**.
   - [Screenshot: Delete check action]
5. Enter a **Reason** for deleting the Check. CDB records this in the deletion log for the Study.
   - [Screenshot: Delete check dialog with reason field]
6. Click **Delete**.

Once you click Delete, CDB begins closing all queries created by the check that aren't closed.

---

## Generate a CSV

You can download a check's results as a CSV for offline review or use in an external system. When Workbench exports check results, it includes all data shown in the check, according to the currently applied CQL statement.

To generate a CSV file of your check:

1. Open the check.
2. From the Check menu, select **Generate CSV**.
   - [Screenshot: Generate CSV action]
3. Workbench begins a job to create the CSV file. When finished, Workbench shows a notification with a link to download the CSV in the bottom-left corner of the screen. You can click this link to download the CSV file.
   - [Screenshot: CSV generated notification]

Once any user generates a CSV for a check, Workbench shows a download link for that CSV in the **Latest Download** column of the Checks page. Click the **Download** icon to download the CSV file.

- [Screenshot: Tooltip for Latest Download CSV]

---

## Automating Queries

A check will open a query on a chosen Item or Event Date.

### When Do Checks Run

CDB runs the check once you save, and then CDB will continue to run the check upon deployment and hourly.

### Quick Queries

A quick query is a standardized message that can be used by data managers when creating queries. Quick queries simplify the querying process by offering a streamlined option to confirm data values as entered while still allowing for custom messages. When configuring a Check Query Action, you can configure the Check to be a Confirm Value type and include dynamic values from other fields as part of the generated Query Messages.

### Add an Automated Query Action

To add an automated query action to a Check:

1. Navigate to **Checks > Undefined** for your Study.
2. Click the Title of the Check to open it.
3. From the **Actions** menu, select **Automated Query Action**.
   - [Screenshot: Actions menu]
4. Select an **Item** or **Event Date** for **Create Query on**.
5. For **Exclude Items with Existing Queries**, select from **Manual**, **EDC System**, and **Workbench Check**. You can select one, two, or all three. If you don't select one of these checkboxes, CDB will open a query regardless of any existing queries.
6. Enter a **Query Message**. This will be used as the query message text.
7. You can include column values in your query message. Select a **Column** from the **Insert column data** drop-down menu to insert a token for that column. When you or another user opens a query, Workbench will insert that column's value in place of the token for the query message.
   - [Screenshot: New query action showing column selection]
8. Click **Save**.

Once you click save, CDB runs the check. After that initial run, CDB will run the check hourly and upon deployment.

### Edit an Action

You can edit the query action associated with a Check.

To edit an automated query action:

1. Navigate to **Checks > Undefined** for your Study.
2. Click the Title of the Check to open it.
3. From the **Actions** menu, select **Automated Query Action**.
   - [Screenshot: Actions menu]
4. In the Query Action panel, click **Edit**.
   - [Screenshot: Edit button]
5. Make the required changes.
6. Click **Save**.

Once you click save, CDB runs the check. Future runs of the check will only reference the currently defined action.

If you change the target object, queries on the original target object are automatically closed.

### Delete an Action (Set as Undefined)

You can delete a query action by setting the target object as Not Defined, which moves the check into the Undefined page.

To delete an action:

1. Navigate to **Checks > Automated** for your Study.
2. Click the Title of the Check to open it.
3. From the **Actions** menu, select **Automated Query Actions**.
   - [Screenshot: Actions menu]
4. In the Query Action panel, click **Edit**.
   - [Screenshot: Edit button]
5. Select **Not Defined** for **Create Query on**.
   - [Screenshot: Not defined option]
6. Click **Save**.

You can now add a new action to the check.

---

## View Queries Created by a Check

You can view a query listing any Queries created by a Check. From the Query Actions panel, click any one of the query listing links near the top of the panel.

- [Screenshot: Query listing links in Query Actions panel]

These links open a query listing filtered to only show queries created by the Check and in the given status (if you clicked one of the status links). **Queries Generated** shows all queries in all statuses created by the check.

---

## Automating Protocol Deviations

A check will open a Protocol Deviation against a specified Subject, Event, Form, or Item.

### When Do Checks Run

CDB runs the check once you save, and then CDB will continue to run the check upon deployment and hourly.

### Add an Automated Protocol Deviation Action

To add an automated protocol deviation action to a Check:

1. Navigate to **Checks > Automated** for your Study.
2. Click the Title of the Check to open it.
3. From the **Actions** menu, select **PD Action**.
   - [Screenshot: Checks PD action menu item]
4. In the Protocol Deviation Action panel, enter the details of your PD. This includes identifying which column to create the PD on.
   - **Create Protocol Deviation on**: Select a column to create your PDs on.
   - **Exclude Items with existing Protocol Deviations**: You can choose to not create the PD when there is an existing PD. Select Manual, EDC System, and/or Workbench Check to prevent PD creation when there's already a PD from that source.
   - **Summary**: Provide a summary explanation of your PDs.
   - **Category**: Select the category for your PDs.
   - **Date of Derivation**: Enter or select the Date of Derivation. This is the date that the derivations occurred.
   - **Severity**: Select the severity of the PDs.
   - **SubCategory**: Select the SubCategory of the PDs.
   - **Date Identified**: Enter or select the Date Identified. This is the date that the derivations were identified (this may occur at or after the Date of Derivation).
   - **Description** (Optional): Enter a description of your PD.
5. When finished, click **Submit**.

Once you click submit, CDB runs the check. After that initial run, CDB will run the check hourly and upon deployment.

- [Screenshot: PD action dialog with all fields]

### Edit an Action

You can edit the protocol deviation action associated with a Check.

To edit a PD action:

1. Navigate to **Checks > Automated** for your Study.
2. Click the Title of the Check to open it.
3. From the **Actions** menu, select **PD Action**.
   - [Screenshot: Checks PD action menu item]
4. In the Protocol Deviation Action panel, click **Edit**.
5. Make the required changes.
6. Click **Save**.

Once you click save, CDB runs the check. Future runs of the check will only reference the currently defined action.

If you change the target object, protocol deviations on the original target object are automatically inactivated.

### Delete an Action (Set as Undefined)

You can delete a protocol deviation action by setting the target object as Not Defined, which moves the check into the Undefined page.

To delete an action:

1. Navigate to **Checks > Automated** for your Study.
2. Click the Title of the Check to open it.
3. From the **Actions** menu, select **PD Action**.
   - [Screenshot: Checks PD action menu item]
4. In the Protocol Deviation Action panel, click **Edit**.
5. Select **Not Defined** for **Create Protocol Deviation on**.
6. Click **Save**.

You can now add a new action to the check.

---

## Viewing Protocol Deviations Created by Checks

You can view a PD listing of any PDs created by a Check. From the Protocol Deviation Actions panel, click any one of the query listing links near the top of the panel.

These links open a PD listing filtered to only show PDs created by the Check and in the given status (if you clicked one of the status links). **PDs Generated** shows all queries in all statuses created by the check.

---

## Form Change Log

You can download the Form Change Log for a Check to review historical changes to the forms referenced by the Check.

To download the Form Change Log:

1. Navigate to the Check that you want to review.
2. From the Check menu, select **Form Change Log**.
   - [Screenshot: Form change log menu option]
3. Workbench begins a job to create the log file. When finished, Workbench shows a notification with a link to download the log in the bottom-left corner of the screen. You can click this link to download.

=== END PAGE ===


================================================================================


=== PAGE: Protocol Deviations ===
URL: https://cdmshelp.veeva.com/gr/monitors/cdb/protocol-deviations/

## Protocol Deviations

Sponsors can track _Protocol Deviations_ for a _Study_ from Veeva Clinical Data, in both EDC and CDB.

Protocol Deviations (PDs) can be created manually or programmatically through Checks in Workbench, or through Rules in EDC. The feature centralizes deviation tracking across EDC and external data sources.

Example use case: tracking third-party lab data conflicts with enrollment criteria.

**Availability**: Clinical DataBase (CDB) is only available to CDB license holders. Contact your Veeva Services representative for details.

---

## Prerequisites

### Feature Enablement

Study designers must enable Protocol Deviations in **Studio > Settings** via the **Enable Protocol Deviations** option.

### Configuration

Study designers must create **Categories**, **Subcategories**, and **Severities** for reference when creating PDs.

### Required Permissions

Users with the standard _CDMS Data Manager_ and _CDMS Lead Data Manager_ study roles can perform the actions described below by default. If your organization uses custom _Study Roles_, your role must grant the following permissions:

- **View Protocol Deviations**: Permission to view PDs
- **Edit Protocol Deviations**: Permission to edit PDs
- **Create Protocol Deviations**: Permission to create PDs

Custom roles require explicit permission grants. If your Study contains restricted data, you must have the _Restricted Data Access_ permission to view it.

---

## Viewing Protocol Deviations

You can view Protocol Deviations in the following ways:

- **Cell Details Panel**: Click a cell marked with the PD icon to view its PDs in the Cell Details panel.
- **Protocol Deviation Listings**: Standard and custom PD listings are available.
- **Core Listings**: Auto-generated per source (e.g., EDC, Labs).
- **All Protocol Deviations Listing**: Available by default showing all PDs across all sources.

---

## Creating Protocol Deviations

### Single PD Creation

1. Navigate to the relevant listing.
2. Click the cell containing the data point.
3. Open the Cell Details panel, select the **Protocol Deviations** tab.
4. Click **Create PD**.
5. Complete the required fields:
   - **Summary**: Text summary of the protocol deviation
   - **Category**: Select from configured categories
   - **Date of Derivation**: The date the deviation occurred
   - **Severity**: Select from configured severity levels
   - **SubCategory**: Select from configured subcategories
   - **Date Identified**: The date the deviation was identified
   - **Description** (Optional): Additional description text
6. Click **Submit**.

### Bulk PD Creation

1. Navigate to the listing.
2. Click the **PDs** button.
3. Select **Create**.
4. Check the desired rows.
5. Click **Apply**.
6. In the Protocol Deviation Action panel, specify the column and complete the required fields (Summary, Category, Date of Derivation, Severity, SubCategory, Date Identified, optional Description).
7. Click **Submit**.

### PD Levels

Protocol Deviations can be created at the following levels:

- **Subject level**
- **Event level**
- **Form level**
- **Item level**

---

## Inactivating Protocol Deviations

You can inactivate a Protocol Deviation to indicate that it no longer requires action.

To inactivate a PD:

1. Navigate to the target PD.
2. Click **Inactivate**.
3. Select a **Change Reason**:
   - **Updated information**
   - **Self-evident correction**
4. Click **Save**.

---

## Viewing & Downloading Protocol Deviations

- View PDs through the **Cell Details** panel or dedicated PD listings.
- Download PDs as CSV from protocol deviation listings using the **Generate CSV** option.
- Alternative: Create an Export Definition for other file formats.

---

## EDC Integration

Protocol Deviations created in Veeva EDC are automatically imported into Workbench for centralized viewing. PDs created in EDC can only be inactivated in CDB, not edited.

=== END PAGE ===


================================================================================


=== PAGE: Creating Views ===
URL: https://cdmshelp.veeva.com/gr/monitors/cdb/creating-views/

## Creating Views

You can create _Views_, which are virtual tables based on the result set of a CQL statement. A _View_ can combine _Forms_ to create _View Listings_. Each view contains rows and columns, where the fields are from one or more real tables in the study database. A _View Listing_ always shows up-to-date data, decorations, and access to the associated queries. Each time you open a view, Workbench recreates the data, using the view's CQL statement.

Some example use cases for views include:

- **Restricting Data Access**: Views provide an additional level of table security by restricting access to a predetermined set of rows and columns.
- **Hiding Data Complexity**: A view can hide the complexity that exists in a multi-table join.
- **Rename Columns**: Users can rename a column within the context of the _View_, without affecting the base tables.
- **Store Complex Queries**: Users can store more complex CQL in _Views_.
- **Simplify Commands for the User**: Users can select information from multiple tables without needing to know how to actually perform a join.
- **Multiple View Facilities**: Workbench supports different views created on the same table for different users.

---

## Prerequisites

### Required Permissions

Users with the standard _CDMS Super User_ study role can perform the actions described below by default. If your vault uses custom _Study Roles_, your role must grant the following permissions:

| Type | Permission Label | Controls |
|------|-----------------|----------|
| Standard Tab | Workbench Tab | Access to the Workbench tab |
| Functional Permission | Browse View | Ability to access the Views tab within Workbench and browse Views. Ability to save a View as a Check |
| Functional Permission | Create View | Ability to create new Views in Workbench |
| Functional Permission | Modify View | Ability to edit (modify) existing Views in Workbench |
| Functional Permission | Delete View | Ability to delete Views in Workbench |

If your _Study_ contains restricted data, you must have the _Restricted Data Access_ permission to view it.

Learn more about Study Roles.

---

## Accessing Views

You can access views from the **Views** area of CDB. You can navigate to the **Views** area from the **Navigation Drawer** or, after you select your _Study_, from the **Study** menu on the **Studies** page.

- [Screenshot: Navigation Drawer showing Views link]
- [Screenshot: Study menu showing Views option]

### How to Open a View

From the **Views** page, you can click a view's **Title** to open the **View**. You can also open a _View_ from the **View** menu:

1. Navigate to **Views** for your _Study_.
2. Locate the _View_ that you want to open in the list.
3. Hover over the **Title** to show the **View** menu.
4. From the **View** menu, select **Open**.
   - [Screenshot: Open option in the View menu]

### Search for a View

You can search for a specific view, using the _Title_, _Category_, _Objective_, _Description_, and _Source_ columns. This search uses "contains".

To search:

1. Navigate to your **Study** in Workbench.
2. In the top navigation bar, click **Search**.
   - [Screenshot: Search button in navigation bar]
3. By default, Workbench searches across all object types. You can select and clear checkboxes in the **Type** drop-down to change which objects Workbench is searching.
   - [Screenshot: Search with Type dropdown showing object types]
4. Select the **Column** to search. The default is **Title**.
5. Enter your **Search Text**.
6. Click **Search** or press Enter to search.
7. Click the view **Title** in the **Results** section to open it.

Workbench shows your search results in the **Results** section of the **Search** panel.

Click **Close** to close the **Search** panel.

### Sort & Filter

You can sort and filter the **Views** page by the following columns:

- Title
- Category
- Objective
- Created On
- Created By
- Modified On
- Modified By
- Last Uploaded

If a column already has a sort or filter applied, Workbench shows the **Sort** icon (for ascending or for descending) and the **Filter** icon (filter_list). You can click these in the Column Header to edit the sort or filter. You can also sort and filter columns that don't already have a sort and filter.

#### How to Sort

To sort the Views page:

1. Navigate to the **Views** page for your Study.
2. Locate the column you want to sort by.
3. In that column, hover to show the **Sort & Filter** button.
4. Click **Sort & Filter** (filter_list).
5. Click to expand **Sort by**.
6. Select **Ascending** or **Descending** for the sort order.

#### How to Filter

To filter the Views page:

1. Navigate to the **Views** page for your _Study_.
2. Locate the column you want to sort by.
3. In that column, hover to show the **Sort & Filter** button.
4. Click **Sort & Filter** (filter_list).
5. Click to expand **Condition**.
6. Select an **Operator**. Workbench uses the entered _Value_ and chosen _Operator_ to compare the values within the column. Learn more about the available comparison operators in the CQL Reference.
7. If required, enter a **Value** compare values against. Note that you can only use a static value and not a function. For dates, use the YYYY-MM-DD format or use the calendar picker.
8. You can also filter by comparisons. After selecting an **Operator**, click **Compare**. Then, you can select from the available columns.
   - [Screenshot: Compare button in filter interface]
   - [Screenshot: Filtered by comparison result]
9. Click **OK**.

#### How to Reset a Filter

To reset (remove) a filter from a column, open the **Sort & Filter** menu and click **Clear**.

### Hide View Columns

You can hide and show columns as needed without removing them from your view using the Hide Columns option.

This setting persists across the object and _Study_ until you unhide the columns.

CDB represents hidden columns with an orange, dotted line. CDB shows one dotted line for each set of hidden columns (columns next to each other that are all hidden).

To hide a column:

1. Navigate to your view.
2. Hover over the **Column Header** to show the **Sort & Filter** menu (filter_list).
3. Click **Hide Column**.
   - [Screenshot: Hide/show columns option]
4. CDB hides the column. Hidden columns are indicated by a dotted orange line. Click **Unhide Columns** to show all hidden columns.

### Show the CQL for a View

To show the CQL for a view:

1. Navigate to **Views** for your _Study_.
2. Locate the _View_ that you want to check in the list.
3. Hover over the **Title** to show the **View** menu.
4. From the **View** menu, select **Show CQL**.
   - [Screenshot: Show CQL option in View menu]

---

## How to Create a View (Listing Builder Method)

1. Navigate to your _Study_ in Workbench.
2. From the **Create New** menu, select **Listing**.
3. Drag and drop **Properties** from **Available Properties** to **Selected Properties** to add them to your view. You can drag a group of properties, or click **Expand** to choose individual properties.
4. Click **Remove** to remove a property from your view.
5. Click **Items** in the left-hand **Listing Builder** menu.
6. Drag and drop **Forms** from **Available Properties** to **Selected Properties** to add them to your view. You can drag an entire **Form**, or click **Expand** to choose individual **Items** on that _Form_.
7. Click **Remove** to remove an item from your view.
8. Click **Arrange** in the left-hand **Listing Builder** menu.
9. Drag and drop properties, forms, and items to reorder them.
10. Click **Rows** in the left-hand **Listing Builder** menu.
11. Select a **Row Structure**:
    - **By Subject**: This option attempts to display data from multiple forms across events in a single row for the subject, independent of the study schedule, and displays all data where subjects match across events. Any selected schedule-related fields, such as _Event Date_ or _Event Name_ are set to null in the listing.
    - **By Schedule**: This option displays form data from different events on separate rows. We recommend this option if schedule-related fields are required. This is the default option for all core listings.
12. Click **Columns** in the left-hand **Listing Builder** menu.
13. Select a **Column Structure**:
    - **Wide (Side by Side)**: With this option, each column represents a single unique item or item property.
    - **Stacked (Union)**: With this option, each column can contain multiple items or item properties stacked together, where the user can include up to five (5) items and/or item properties per column.
14. Click **Aliases** in the left-hand **Listing Builder** menu.
15. Enter a **Column Alias** for any columns that you want to use non-default headers.
16. Click **Sort & Filter** in the left-hand **Listing Builder** menu.
17. Use the **Sort & Filter** menu to apply sort orders and filters to any columns.
18. Optional: Click **Preview** to preview your view.
19. Click **Validate and Save**.
20. Enter a **Title** for your view. Note that this _Title_ must be unique within your _Study_.
21. Enter a **Short Title**.
22. Choose a **Category** from your view.
23. Optional: To create a new category, clear the _Category_ field's text and enter your category name. If a category with the same name doesn't already exist, press Enter or select **Add Category** from the drop-down.
24. Enter a **Description**.
25. Click **Save**. Workbench saves your view and opens it.

---

## How to Create a View with CQL (Save as View from Listing)

To create a new _View_:

1. Navigate to the listing from which you want to create a _View_.
2. From the **Listing** menu, select **Save as View**.
   - [Screenshot: Save as View option in Listing menu]
3. Enter a **Title**. The title can't contain any spaces. Note that this value must be unique within the _Study_.
4. Optional: Enter a **Short Title**.
5. Optional: Enter a **Description**.
6. Click **Save**.
   - [Screenshot: Save as View dialog with fields filled in]

---

## CQL Limitations when Defining Views

The following CQL functionality isn't supported when defining a _View_:

- `select *`
- `UnPivot()`
- Duplicate column aliases
- `@Form` attributes other than `@Form.SeqNbr` in the projection
- `@ItemGroup` attributes other than `@ItemGroup.SeqNbr` in the projection

---

## CQL Limitations when Referencing Views

The following are limitations when referencing a _View_ in a custom listing:

- Referencing a _View_ inside another _View_ isn't supported.
- Inclusion of a view's `@Form` and `@ItemGroup` attributes in the projection or filter (`WHERE` clause) isn't supported.
- If using `On Subject ALIGN`, the _View_ must not use `UNALIGN`.
- When joining a _View_ with another _Form_ or _View_ using `On Subject`, the _View_ must use `On Subject`.

---

## Pin Columns in a View

You can pin columns in your view so that those columns remain visible even when you scroll to the right.

To pin columns:

1. Navigate to the _View_ you want to modify.
2. Click push_pin **Columns**.
3. Select a **Number** of columns to pin. This is a count of columns from the left, the leftmost column being 1.
4. Click outside of the **Pin Columns** menu to close it.

Workbench pins the columns, showing a bolded border on the right side of the rightmost pinned column.

---

## How to Edit a View

If you created your view in the Listing Builder, you can edit it with the Listing Builder or by modifying its CQL statement in the CQL Editor. Otherwise, you can only edit the view's CQL or its properties.

### To modify a view in the Listing Builder:

1. Navigate to your _Study_ in Workbench.
2. Open the **Views** page from either the **Study** menu or the **Navigation Drawer**.
3. Locate the view you want to edit.
4. Click the view's **Title** to open it.
5. Click **Modify**.
6. Make your changes.
7. Optional: Click **Preview** to preview your view. This opens a preview of your view in a new window.
8. Click **Validate and Save**.

### Properties

To edit a view's properties:

1. Navigate to the **View** you want to edit.
2. From the **View** menu, select **Properties**.
   - [Screenshot: Edit properties option in View menu]
3. In the **Properties** dialog, click **Edit**.
4. Make your changes.
5. Click **Save**.

### CQL Statement

To edit the CQL statement for a view:

1. Navigate to the **View** you want to edit.
2. From the **Actions** menu, select **CQL Editor**. Workbench opens the CQL Editor in the bottom half of your browser window.
   - [Screenshot: CQL Editor action in Actions menu]
3. Make your changes to the statement. See the CQL Reference for details about creating a CQL statement.
4. Click **Apply**. If there are no errors in your statement, CDB updates the listing to reflect the results of your statement. If there are errors, CDB displays them in a banner above the Query field. Resolve them, and then click **Apply** again.
   - [Screenshot: Apply button]
5. Optional: Click **Reset** to return the saved statement.
   - [Screenshot: Reset button]
6. Click **Close** (X) to close the CQL Editor.
7. To save the changes to your _View_, click **Save**.
   - [Screenshot: Save button]
8. In the confirmation dialog, click **Save**.

---

## Copy a View with Save As

You can create a copy of a _View_ using the Save As option.

To copy a _View_:

1. Navigate to the _View_ you want to copy.
2. From the **View** menu, select **Save As**.
   - [Screenshot: Save As option in View menu]
3. Enter a **Title** for your new view.
4. Enter a **Short Title**.
5. Optional: Enter a **Description**.
6. Click **Save**.

---

## How to Delete a View

You can delete views. If you delete a view, any custom listings or export definitions that reference the deleted _View_ are marked as _Invalid_.

To delete a view:

1. Navigate to the **Views** tab.
2. Locate the _View_ you want to delete in the list.
3. Hover over the **Title** to show the **View** menu.
4. From the **View** menu, select **Delete**.
   - [Screenshot: Delete option in View menu]
5. In the confirmation dialog, click **Delete**.

---

## Example: Simplify CQL for Two Adverse Event Forms

If your _Study_ uses two different _Adverse Event_ forms (_Adverse_Event_ and _Serious_Adverse_Event_), you could use `UnionAll()` to create a _Custom Listing_ showing data from both forms.

**Original Custom Listing CQL (Complex):**

```sql
select @HDR.Site.Number as `Site Number`
     , @HDR.Subject.Name as `Subject ID`
     , @HDR.Event.Name as `Event Name`
     , AETERM as AE_1
     , AESEV as AE_2
     , AESDTC as AE_3
from Adverse_Event as AE,
(select distinct @HDR.Subject.Name as SubjName, @Form.SeqNbr as AEID, AETERM)
from AE3001_LV1
WHERE (@Form.Status = 'submitted__v' or @HDR.Event.Status IN ('did_not_occur__v')) AND AETERM is not NULL) as AE

union all

select @HDR.Site.Number as `Site Number`
     , @HDR.Subject.Name as `Subject ID`
     , @HDR.Event.Name as `Event Name`
     , AETERM as AE_1
     , AESEV as AE_2
     , AESDTC as AE_3
from Adverse_Event as SAE,
(select distinct @HDR.Subject.Name as SubjName, @Form.SeqNbr as AEID, AETERM)
from AE3001_LV1
WHERE (@Form.Status = 'submitted__v' or @HDR.Event.Status IN ('did_not_occur__v')) AND AETERM is not NULL) as SAE
```

However, this is a complicated CQL statement and may be difficult for users to work with. You can create a _View_ based on this listing (_View_AE_), and then modify the _Custom Listing_ that references the _View_ as the source, instead of both _Forms_. This significantly shortens the CQL statement.

**View_AE CQL:**

```sql
select @HDR.Site.Number as `Site Number`
     , @HDR.Subject.Name as `Subject ID`
     , @HDR.Event.Name as `Event Name`
     , AETERM as AE_1
     , AESEV as AE_2
     , AESDTC as AE_3
from Adverse_Event as AE,
WHERE (@Form.Status = 'submitted__v' or @HDR.Event.Status IN ('did_not_occur__v')

union all

select @HDR.Site.Number as `Site Number`
     , @HDR.Subject.Name as `Subject ID`
     , @HDR.Event.Name as `Event Name`
     , AETERM as AE_1
     , AESEV as AE_2
     , AESDTC as AE_3
from Adverse_Event as SAE,
WHERE (@Form.Status = 'submitted__v' or @HDR.Event.Status IN ('did_not_occur__v')
```

**Custom Listing Referencing View_AE:**

```sql
select V_AE.`Site Number`
     , V_AE.`Subject ID`
     , V_AE.`Event Name`
     , V_AE.`AE_1`
     , V_AE.`AE_2`
     , V_AE.`AE_3`
from View_AE as V_AE,
(select distinct @HDR.Subject.Name as `Subject Name`, @Form.SeqNbr as AEID, AETERM
from AE3001_LV1
WHERE (@Form.Status = 'submitted__v' or @HDR.Event.Status IN ('did_not_occur__v')) AND AETERM is not NULL) as AE
WHERE V_AE.@HDR.Subject.Name = AE.@HDR.Subject.Name
```

=== END PAGE ===
