# Co-Build Lead Generation System

Automated lead scraping system for finding coaches, consultants, agencies, and service providers in Riga, Latvia using the WAT framework (Workflows, Agents, Tools).

## 📊 What This System Does

Automatically generates **50 qualified leads per week** by scraping Instagram and LinkedIn for business owners who match your ideal customer profile:

- 🎯 **Target Audience**: Coaches, consultants, course creators, service providers, small agencies
- 📍 **Geography**: Based in Riga, Latvia OR speaks Latvian/Russian
- 🔧 **Pain Point**: Shows signs of "tool chaos" (multiple disconnected tools)
- 💰 **Revenue Range**: €2.5k-€10k monthly (indicated by follower count, engagement)

## 🏗️ Architecture (WAT Framework)

### Workflows (Instructions)
- **`workflows/generate_leads.md`** - Complete SOP for lead generation process
- Defines objectives, inputs, outputs, edge cases, success criteria

### Agents (Coordination)
- **You** (via n8n workflow) - Makes decisions, handles errors, orchestrates tools
- Intelligent scheduling, filtering, and notification handling

### Tools (Execution)
- **`tools/scrape_leads_firecrawl.py`** - Python script for deterministic web scraping
- Firecrawl API integration for Instagram/LinkedIn data extraction

## 📁 Project Structure

```
.
├── .env                          # API keys (gitignored)
├── .env.example                  # Template for environment variables
├── CLAUDE.md                     # WAT framework instructions
├── README.md                     # This file
├── SETUP_INSTRUCTIONS.md         # Step-by-step n8n setup guide
│
├── workflows/
│   ├── generate_leads.md         # Lead generation workflow SOP
│   └── cobuild_lead_generation.json  # n8n workflow (import this!)
│
└── tools/
    └── scrape_leads_firecrawl.py # Firecrawl scraping tool
```

## 🚀 Quick Start

### Prerequisites
1. n8n Cloud account (https://n8n.io)
2. Firecrawl API key (you have: `fc-31c433784440482697eb9bf663566f99`)
3. Google account with Sheets + Gmail access

### Installation

**1. Set up environment:**
```bash
cp .env.example .env
# .env is already populated with your API keys
```

**2. Follow setup guide:**
Open `SETUP_INSTRUCTIONS.md` and follow all steps to:
- Configure n8n Cloud
- Import the workflow
- Connect Google Sheets + Gmail credentials
- Test and activate

**3. You're done!**
Every Sunday at 8:00 PM (Riga time), you'll receive 50 new leads via email.

## 📧 What You'll Receive

### Weekly Email Notification
Sent to: **info@buildwithstep.com**

Contains:
- Total lead count (target: 50)
- Breakdown by platform (Instagram/LinkedIn)
- Breakdown by business type (Coach/Consultant/Agency/Mentor)
- Number with geographic matches
- Number with tool chaos indicators
- Direct link to Google Sheet with full data

### Google Sheet (Created Each Run)
Name: **"Co-Build Leads - [Date]"**

Columns:
| Column | Description |
|--------|-------------|
| name | Profile name |
| profile_url | Instagram or LinkedIn URL |
| platform | "Instagram" or "LinkedIn" |
| business_type | Coach, Consultant, Agency, Mentor, etc. |
| geographic_match | true/false (Riga/Latvia connection) |
| tool_mentions | Comma-separated list of tools found |
| follower_count | Follower/connection count |
| description | Profile bio (first 200 characters) |
| scraped_at | Timestamp |

## 🎯 How It Works

### Workflow Execution Flow

```
┌─────────────────────┐
│  Schedule Trigger   │
│  (Sunday 8PM EET)   │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     │           │
     ▼           ▼
┌─────────┐  ┌─────────┐
│Instagram│  │LinkedIn │
│ Scraper │  │ Scraper │
└────┬────┘  └────┬────┘
     │           │
     └─────┬─────┘
           │
           ▼
    ┌────────────┐
    │Merge Leads │
    │  (50 max)  │
    └──────┬─────┘
           │
           ▼
    ┌────────────────┐
    │Create New Sheet│
    │  (Google)      │
    └──────┬─────────┘
           │
           ▼
    ┌────────────────┐
    │ Write Leads    │
    │  to Sheet      │
    └──────┬─────────┘
           │
           ▼
    ┌────────────────┐
    │Generate Summary│
    │  Statistics    │
    └──────┬─────────┘
           │
           ▼
    ┌────────────────┐
    │  Send Email    │
    │ Notification   │
    └────────────────┘
```

### Filtering Logic

**Stage 1: Keyword Matching**
Profiles must contain at least one target keyword:
- English: coach, coaching, consultant, consulting, mentor, agency
- Latvian: koučs, konsultants, mentors
- Russian: коуч, консультант, наставник, тренер

**Stage 2: Geographic Filtering (Preferred)**
Profiles mentioning: Riga, Latvia, Latvija, Рига, Латвия

**Stage 3: Tool Chaos Detection (Bonus)**
Looks for mentions of: Calendly, Linktree, Stripe, Systeme.io, WhatsApp, Typeform, Zoom, Kajabi, Teachable, Notion, Airtable

## ⚠️ Current Limitations

### Firecrawl Credit Constraint
- **Total available**: 900 credits
- **Estimated usage per run**: 400-500 credits
- **Remaining runs**: 1-2 weeks

### ⚡ Action Required: Migrate to Apify
After this week, you'll need to:
1. Sign up for Apify (free $5/month credits)
2. Get API token
3. Request workflow update to use Apify instead

### Other Limitations
- **Instagram**: Can only scrape public profiles
- **LinkedIn**: Limited without authentication, may require LinkedIn account
- **Contact info**: Email/phone not always available in public profiles
- **No outreach**: System only collects leads, doesn't contact them

## 🔧 Customization Options

### Change Lead Count
Edit the Code nodes in n8n workflow:
```javascript
if (instagramLeads.length >= 25) break;  // Change 25 to desired number
```

### Adjust Schedule
Modify the cron expression in Schedule Trigger node:
- Daily at 9 AM: `0 9 * * *`
- Mondays at 6 PM: `0 18 * * 1`
- Twice weekly: Use multiple schedule triggers

### Add/Remove Keywords
Edit the `TARGET_KEYWORDS` array in the Code nodes:
```javascript
const TARGET_KEYWORDS = [
  'coach', 'consultant',  // Add your keywords here
  'koučs', 'konsultants'
];
```

### Change Notification Email
Edit the "Send Email Notification" node:
- Change "Send To" field to different email address

## 📊 Monitoring & Maintenance

### Check Workflow Status
1. Log into n8n Cloud
2. Go to "Executions" sidebar
3. View all runs (green = success, red = error)

### View Collected Leads
1. Open Google Drive
2. Find sheets named "Co-Build Leads - [Date]"
3. All leads with full details

### Track Firecrawl Usage
1. Visit https://firecrawl.dev dashboard
2. Check remaining credits
3. Plan Apify migration when low

## 🆘 Troubleshooting

### Common Issues

**"Authentication failed" - Google Sheets**
- Go to n8n Credentials
- Reconnect Google Sheets account
- Re-authenticate

**"Rate limit exceeded" - Firecrawl**
- Credits depleted
- Wait for reset OR upgrade plan
- Migrate to Apify (recommended)

**No leads found (0 results)**
- Profiles may be private
- Adjust search keywords
- Check Firecrawl dashboard for errors

**Email not received**
- Check spam/junk folder
- Verify Gmail credential connected correctly
- Check workflow execution logs for errors

## 🔄 Roadmap

### Version 1.0 (Current)
- ✅ Automated weekly scraping
- ✅ Instagram + LinkedIn
- ✅ Basic filtering (keywords + geo)
- ✅ Google Sheets storage
- ✅ Email notifications

### Version 2.0 (Next Week)
- 🔲 Migrate to Apify (sustainable credits)
- 🔲 Better profile discovery (search algorithms)
- 🔲 Duplicate detection

### Version 3.0 (Future)
- 🔲 Email finding (Hunter.io integration)
- 🔲 Lead scoring (quality ranking)
- 🔲 Enrichment (company data, engagement metrics)
- 🔲 CRM integration (HubSpot, Pipedrive)

## 📖 Documentation

- **`SETUP_INSTRUCTIONS.md`** - Complete n8n setup walkthrough
- **`workflows/generate_leads.md`** - Detailed workflow documentation
- **`CLAUDE.md`** - WAT framework principles

## 🤝 Getting Help

1. **Check execution logs** in n8n
2. **Review error messages** - they're usually descriptive
3. **Test nodes individually** - Isolate the problem
4. **Contact me** - Share error messages for debugging

## 🎉 Success Metrics

After setup, you should see:
- ✅ Workflow running every Sunday at 8 PM
- ✅ New Google Sheet created each week
- ✅ 40-50 leads per run (target: 50)
- ✅ Email notification received
- ✅ ~80%+ with geographic match
- ✅ ~50%+ with tool chaos indicators

## 📝 License & Usage

This system is built for Co-Build's internal lead generation.

**Important:**
- Only scrape public profiles
- Respect platform terms of service
- GDPR compliant (legitimate business interest)
- Don't use data for spam/unsolicited outreach without consent

---

**Version:** 1.0 (Firecrawl)
**Created:** 2024-02-09
**Framework:** WAT (Workflows, Agents, Tools)
**Status:** Production Ready ✅

**Next Action:** Follow `SETUP_INSTRUCTIONS.md` to deploy!
