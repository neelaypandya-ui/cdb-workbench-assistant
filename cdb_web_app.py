#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CDB Workbench Assistant - Web UI
=================================
Flask-based web interface for the CDB Workbench Agent v2.0.
Reuses all scenarios, knowledge base, and search functions from the CLI agent.

Usage:
    pip install flask
    python cdb_web_app.py
    Open http://127.0.0.1:5000
"""

import re
import urllib.request
from flask import Flask, render_template, request, jsonify, Response
from cdb_workbench_agent import (
    SCENARIOS,
    KNOWLEDGE_BASE,
    TOPIC_INDEX,
    FOLLOW_UPS,
    search_scenarios,
    search_topics,
)
from cdb_knowledge_data import NEXT_STEPS

app = Flask(__name__)

# ── Activity-to-topic mapping for "what next" context extraction ─────────
# When a user says "I've imported packages, what next?" we extract the activity
# from the query itself and map it to the relevant NEXT_STEPS key.
ACTIVITY_MAP = [
    # (keywords/phrases to match, NEXT_STEPS topic key)
    # Order matters: more specific patterns first
    (r"(imported|uploaded|import).*(3pd|third.?party|3rd.?party|package|csv|data.?file)", "importing_3pd"),
    (r"(imported|import).*(edc|vault|veeva)", "importing_edc_data"),
    (r"(imported|import).*(reference|ref.?data)", "importing_reference_data"),
    (r"(set.?up|configur|creat).*(key.?map|mapping)", "key_mapping"),
    (r"(built|created|configured|set.?up).*(manifest|import.?package|package.?config)", "import_package_config"),
    (r"(fix|resolv|address).*(error|import.?error|issue)", "import_errors"),
    (r"(created|built|made|set.?up).*(custom.?list|listing)", "custom_listings"),
    (r"(used|tried|built.?with|opened).*(listing.?builder|builder|drag.?and.?drop)", "listing_builder"),
    (r"(created|built|set.?up|made).*(check|automated.?check|data.?check)", "checks"),
    (r"(created|built|made).*(view)", "views"),
    (r"(created|opened|raised|sent).*(quer|queries)", "queries"),
    (r"(created|opened|raised).*(observation)", "observations"),
    (r"(created|logged|raised).*(protocol.?deviation|pd\b)", "protocol_deviations"),
    (r"(enabled|set.?up|started).*(review|review.?listing)", "review_listings"),
    (r"(sorted|filtered|organiz).*(data|listing|column)", "sort_filter"),
    (r"(created|set.?up|built|configur).*(export|export.?def)", "exports"),
    (r"(deployed|pushed|moved).*(prod|production|live)", "deployments"),
    (r"(cloned|copied).*(stud|listing|check)", "cloning"),
    (r"(checked|reviewed|viewed).*(dashboard|review.?dashboard|progress)", "review_dashboard"),
    (r"(checked|reviewed|viewed).*(clean.?patient|tracker|subject)", "clean_patient_tracker"),
    (r"(checked|reviewed|viewed).*(audit|audit.?log|import.?log)", "audit_log"),
    (r"(set.?up|configur).*(notification|alert|email)", "source_notifications"),
    (r"(set.?up|configur|assigned).*(user|source.?user|data.?provider)", "source_users"),
    (r"(set.?up|configur).*(unblind|blind)", "unblinding_rules"),
    (r"(set.?up|configur).*(mask|blinded.?data)", "mask_blinded_data"),
    (r"(configur).*(core.?listing)", "configuring_core_listings"),
    (r"(finished|completed|done).*(review|reviewing|data.?review|cleaning)", "review_listings"),
    (r"(finished|completed|done).*(import|importing|upload)", "importing_3pd"),
    (r"(finished|completed|done).*(deploy|deploying)", "deployments"),
    (r"(finished|completed|done).*(export|exporting)", "exports"),
    (r"(finished|completed|done).*(check|checks)", "checks"),
    (r"(finished|completed|done).*(listing|custom.?listing)", "custom_listings"),
    (r"(read|learned|studied|reviewed).*(cql|query.?language)", "cql_reference"),
    (r"(opened|navigat|explored|logged.?in|started)", "navigation"),
    (r"(imported|loaded|upload)", "importing_3pd"),  # generic import fallback
]

# Master ordered workflow for when there's no context at all
CDB_WORKFLOW = """
CDB WORKBENCH - COMPLETE WORKFLOW
===================================

Here is the full process from start to finish, in order:

PHASE 1: SET UP YOUR STUDY
  1. Open your study from the Studies page
  2. Review the Dashboard for study overview
  3. Familiarize yourself with navigation (sidebar, top menu)

PHASE 2: IMPORT YOUR DATA
  4. Verify EDC data imports automatically (every 15 min)
  5. Import 3rd Party Data if needed (CSV + manifest ZIP)
  6. Set up Key Mappings if values don't match between sources
  7. Import Reference Data if needed for cross-referencing

PHASE 3: REVIEW & ORGANIZE
  8. Open Core Listings to see your imported data
  9. Create Custom Listings for your specific views
  10. Sort and filter data to focus on what matters
  11. Use the Listing Builder for drag-and-drop listing creation

PHASE 4: DATA CLEANING
  12. Create Queries on questionable data points
  13. Create Observations for team discussion before querying
  14. Log Protocol Deviations when protocol was violated
  15. Create Checks to automate query generation
  16. Enable Review Listings to track row-by-row progress

PHASE 5: EXPORT & DEPLOY
  17. Create Export Definitions to package data for delivery
  18. Set up scheduled exports and FTP delivery
  19. Deploy approved listings, checks, and views to production
  20. Monitor deployment status and verify in production

PHASE 6: MONITOR & MAINTAIN
  21. Track progress on the Review Dashboard
  22. Use Clean Patient Tracker for per-subject status
  23. Review Import and Export Audit Logs
  24. Set up notifications for import/export events

WHERE ARE YOU IN THIS PROCESS?
  Tell me what you've done so far and I'll guide you
  to the exact next step. For example:
    - "I've imported my 3PD packages, what next?"
    - "I've created my checks, what next?"
    - "I've finished reviewing data, what next?"
"""


def extract_activity_context(query_lower):
    """Try to extract what the user has done from their query text.

    Returns a NEXT_STEPS key if a matching activity is found, else None.
    """
    for pattern, topic_key in ACTIVITY_MAP:
        if re.search(pattern, query_lower, re.IGNORECASE):
            if topic_key in NEXT_STEPS:
                return topic_key
    return None

# ── Sidebar category structure ───────────────────────────────────────────────

SIDEBAR_CATEGORIES = [
    {
        "name": "Getting Started",
        "icon": "compass",
        "topics": ["1", "2"],
    },
    {
        "name": "Listings",
        "icon": "table",
        "topics": ["3", "4", "5", "6", "7", "8"],
    },
    {
        "name": "Data Quality",
        "icon": "check-circle",
        "topics": ["9", "10", "11", "12", "13", "14"],
    },
    {
        "name": "Data Management",
        "icon": "database",
        "topics": ["15", "16", "17", "18", "19", "20", "21"],
    },
    {
        "name": "Export & Deployment",
        "icon": "upload",
        "topics": ["22", "23", "24", "25", "26"],
    },
    {
        "name": "Monitoring & Admin",
        "icon": "settings",
        "topics": ["27", "28", "29", "30", "31", "32", "33", "34", "35"],
    },
    {
        "name": "Reference",
        "icon": "book-open",
        "topics": ["36", "37", "38", "39"],
    },
]


def build_sidebar_data():
    """Build structured sidebar data from TOPIC_INDEX and KNOWLEDGE_BASE."""
    categories = []
    for cat in SIDEBAR_CATEGORIES:
        items = []
        for num in cat["topics"]:
            key = TOPIC_INDEX.get(num)
            if key and key in KNOWLEDGE_BASE:
                items.append({
                    "number": num,
                    "key": key,
                    "title": KNOWLEDGE_BASE[key]["title"],
                })
        categories.append({
            "name": cat["name"],
            "icon": cat["icon"],
            "entries": items,
        })
    return categories


QUICK_ACTIONS = [
    {"label": "Import 3PD", "query": "how do I import 3rd party data"},
    {"label": "Create Check", "query": "how do I create a check"},
    {"label": "Deploy", "query": "how do I deploy to production"},
    {"label": "CQL Guide", "query": "CQL quick start guide with examples"},
    {"label": "Export Data", "query": "how do I export data"},
    {"label": "Error Codes", "query": "import error codes reference"},
]


# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    sidebar = build_sidebar_data()
    return render_template("index.html", sidebar=sidebar, quick_actions=QUICK_ACTIONS)


@app.route("/api/search", methods=["POST"])
def api_search():
    """Main search endpoint. Replicates the CLI's priority logic."""
    data = request.get_json(force=True)
    query = (data.get("query") or "").strip()
    context_key = data.get("context")  # last topic the user viewed

    if not query:
        return jsonify({"error": "Empty query"}), 400

    input_lower = query.lower().strip()

    # 0. Context-aware "what next" detection
    next_patterns = re.compile(
        r"(what('?s| do i do| should i do| is)?\s*(the\s*)?(next|now)|"
        r"next\s*step|what\s*now|then\s*what|what\s*after|"
        r"now\s*what|what\s*to\s*do|proceed|continue|go\s*from\s*here|"
        r"i('ve| have)\s+\w+.*what\s*(next|now|do|should)|"
        r"done\s+\w+.*what\s*(next|now)|"
        r"finished\s+\w+.*what|"
        r"after\s+(i|we)\s|"
        r"i('ve| have)\s+(just\s+)?(imported|created|set.?up|built|deployed|"
        r"exported|configured|enabled|uploaded|finished|completed|done))",
        re.IGNORECASE,
    )

    if next_patterns.search(input_lower):
        # Priority 1: Extract context from what the user described doing
        activity_key = extract_activity_context(input_lower)
        # Priority 2: Fall back to the last topic they viewed
        resolved_key = activity_key or context_key

        if resolved_key and resolved_key in NEXT_STEPS:
            ns = NEXT_STEPS[resolved_key]
            follow_up_queries = ns.get("follow_ups", [])
            follow_up_chips = []
            for fq in follow_up_queries:
                if fq.isdigit() and fq in TOPIC_INDEX:
                    k = TOPIC_INDEX[fq]
                    follow_up_chips.append(f"Type '{fq}' for {KNOWLEDGE_BASE[k]['title']}")
                else:
                    follow_up_chips.append(f"Ask '{fq}'")
            return jsonify({
                "type": "topic",
                "key": resolved_key,
                "title": ns["title"],
                "content": ns["content"],
                "follow_ups": follow_up_chips,
                "related": [],
            })

        # No context at all: show the full CDB workflow
        return jsonify({
            "type": "topic",
            "key": None,
            "title": "CDB Workbench - Complete Workflow Guide",
            "content": CDB_WORKFLOW,
            "follow_ups": [
                "Ask 'I\\'ve imported packages, what next?'",
                "Ask 'I\\'ve created checks, what next?'",
                "Ask 'I\\'ve finished reviewing, what next?'",
            ],
            "related": [],
        })

    # 1. Direct topic number
    if input_lower in TOPIC_INDEX:
        key = TOPIC_INDEX[input_lower]
        topic = KNOWLEDGE_BASE[key]
        follow_ups = FOLLOW_UPS.get(key, [])
        # Find related topics
        related = []
        return jsonify({
            "type": "topic",
            "key": key,
            "title": topic["title"],
            "content": topic["content"],
            "follow_ups": follow_ups,
            "related": related,
        })

    # 2. Search SCENARIOS first
    scenario, s_score = search_scenarios(query)

    # 3. Search TOPICS
    topic_matches = search_topics(query)
    t_score = topic_matches[0][1] if topic_matches else 0

    # 4. Scenario wins if score is high enough
    if scenario and s_score >= 30 and s_score >= t_score:
        return jsonify({
            "type": "scenario",
            "title": scenario["title"],
            "content": scenario["content"],
            "follow_ups": [],
            "related": [],
        })

    # 5. Topic match
    if topic_matches and t_score >= 8:
        best_key = topic_matches[0][0]
        topic = KNOWLEDGE_BASE[best_key]
        follow_ups = FOLLOW_UPS.get(best_key, [])

        related = []
        if len(topic_matches) > 1 and topic_matches[1][1] >= t_score * 0.5:
            for key, score in topic_matches[1:3]:
                if score >= 5:
                    for num, k in TOPIC_INDEX.items():
                        if k == key:
                            related.append({
                                "number": num,
                                "key": key,
                                "title": KNOWLEDGE_BASE[key]["title"],
                            })
                            break

        return jsonify({
            "type": "topic",
            "key": best_key,
            "title": topic["title"],
            "content": topic["content"],
            "follow_ups": follow_ups,
            "related": related,
        })

    # 6. Scenario as fallback even with lower score
    if scenario and s_score >= 15:
        return jsonify({
            "type": "scenario",
            "title": scenario["title"],
            "content": scenario["content"],
            "follow_ups": [],
            "related": [],
        })

    # 7. No match
    return jsonify({
        "type": "no_match",
        "title": "No Match Found",
        "content": (
            "I couldn't find a specific match. Try one of these:\n\n"
            "  - Paste the EXACT message you see in CDB Workbench\n"
            "  - Type an error code like \"P-001\" or \"D-003\"\n"
            "  - Ask a specific question: \"How do I create a custom listing?\"\n"
            "  - Click a topic in the sidebar to browse all 24 topics\n\n"
            "COMMON QUESTIONS:\n"
            "  \"this source has changes that requires an approval\"\n"
            "  \"how do i import 3rd party data\"\n"
            "  \"how do i create a check\"\n"
            "  \"how do i deploy to production\"\n"
            "  \"my listing shows no data\"\n"
            "  \"how do i export data\""
        ),
        "follow_ups": [],
        "related": [],
    })


@app.route("/api/topic/<key>")
def api_topic(key):
    """Fetch a specific topic by its knowledge base key."""
    if key not in KNOWLEDGE_BASE:
        return jsonify({"error": "Topic not found"}), 404

    topic = KNOWLEDGE_BASE[key]
    follow_ups = FOLLOW_UPS.get(key, [])
    return jsonify({
        "type": "topic",
        "key": key,
        "title": topic["title"],
        "content": topic["content"],
        "follow_ups": follow_ups,
        "related": [],
    })


@app.route("/api/img/<path:img_path>")
def proxy_image(img_path):
    """Proxy images from cdmshelp.veeva.com to avoid hotlink blocking."""
    url = f"https://cdmshelp.veeva.com/{img_path}"
    try:
        req = urllib.request.Request(url)
        req.add_header("User-Agent", "Mozilla/5.0")
        resp = urllib.request.urlopen(req, timeout=15)
        data = resp.read()
        content_type = resp.headers.get("Content-Type", "image/png")
        return Response(data, content_type=content_type,
                        headers={"Cache-Control": "public, max-age=86400"})
    except Exception:
        return Response(status=404)


if __name__ == "__main__":
    print("\n  CDB Workbench Assistant - Web UI")
    print("  ================================")
    print("  Open http://127.0.0.1:5050 in your browser\n")
    app.run(debug=True, port=5050)
