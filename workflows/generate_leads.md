# Lead Generation Workflow

**Objective**: Generate qualified leads for Co-Build by scraping Instagram and LinkedIn for coaches, consultants, agencies, and service providers in Riga/Latvia who show signs of tool chaos and founder dependency.

**Frequency**: Weekly (Every Sunday at 8:00 PM EET/Riga timezone)

**Target**: 50 leads per run

## Overview

This workflow automates lead discovery by:
1. Scraping Instagram and LinkedIn profiles based on target keywords
2. Filtering for geographic relevance (Riga, Latvia, Latvian/Russian speakers)
3. Identifying business types (coaches, consultants, agencies, service providers)
4. Detecting "tool chaos" signals (mentions of multiple tools like Calendly, Linktree, Stripe, etc.)
5. Storing qualified leads in a new Google Sheet each run
6. Sending email notification with summary to info@buildwithstep.com

## Required Inputs

- **Platforms**: Instagram, LinkedIn
- **Target Keywords**:
  - English: coach, consultant, mentor, agency, service provider, course creator
  - Latvian: koučs, konsultants, mentors
  - Russian: коуч, консультант, наставник, тренер, эксперт
- **Geographic Filters**: Riga, Latvia, Latvian language, Russian language
- **Max Leads**: 50 per run

## Tools Used

### Primary Tool: `scrape_leads_firecrawl.py`
- **Location**: `tools/scrape_leads_firecrawl.py`
- **Purpose**: Scrapes social media profiles using Firecrawl API
- **Usage**:
  ```bash
  python tools/scrape_leads_firecrawl.py \
    --platform instagram \
    --keywords "coach,consultant,mentor" \
    --max-leads 25 \
    --output .tmp/instagram_leads.json
  ```

### Supporting Services:
- **Firecrawl API**: Web scraping service
- **n8n Cloud**: Workflow automation platform
- **Google Sheets API**: For storing leads
- **Gmail API**: For sending notifications

## Data Captured Per Lead

| Field | Description | Example |
|-------|-------------|---------|
| name | Profile name | "Anna Ivanova" |
| profile_url | Full profile URL | https://instagram.com/anna_coach |
| platform | Source platform | "instagram" or "linkedin" |
| business_type | Type of business | "Coach", "Consultant", "Agency", "Mentor" |
| geographic_match | Located in target area | true/false |
| tool_mentions | Tools mentioned in profile | ["calendly", "linktree"] |
| follower_count | Number of followers/connections | "1.2K" |
| description | Profile bio/description | First 200 characters |
| scraped_at | Timestamp | "2024-02-09 20:00:00" |

## Expected Outputs

### 1. Google Sheet (created each run)
- **Naming format**: "Co-Build Leads - [Date]"
- **Example**: "Co-Build Leads - 2024-02-09"
- **Location**: Google Drive
- **Columns**: All fields from "Data Captured Per Lead" above

### 2. Email Notification
- **To**: info@buildwithstep.com
- **Subject**: "Co-Build Lead Generation Complete - [Date]"
- **Content**:
  ```
  Lead generation completed successfully!

  📊 Summary:
  - Total leads: 50
  - Instagram: 25
  - LinkedIn: 25

  Breakdown by business type:
  - Coaches: 30
  - Consultants: 15
  - Agencies: 3
  - Mentors: 2

  Geographic matches: 42
  Profiles with tool chaos indicators: 28

  View the full list:
  [Link to Google Sheet]
  ```

## n8n Workflow Steps

### Step 1: Schedule Trigger
- **Node Type**: Schedule Trigger
- **Schedule**: Every Sunday at 8:00 PM (Europe/Riga timezone)
- **Cron Expression**: `0 20 * * 0`

### Step 2: Scrape Instagram Leads
- **Node Type**: HTTP Request (or Execute Command)
- **Action**: Call `scrape_leads_firecrawl.py` for Instagram
- **Parameters**:
  - platform: instagram
  - keywords: coach,consultant,mentor,koučs,konsultants
  - max-leads: 25
- **Output**: JSON file with Instagram leads

### Step 3: Scrape LinkedIn Leads
- **Node Type**: HTTP Request (or Execute Command)
- **Action**: Call `scrape_leads_firecrawl.py` for LinkedIn
- **Parameters**:
  - platform: linkedin
  - keywords: coach,consultant,mentor
  - max-leads: 25
- **Output**: JSON file with LinkedIn leads

### Step 4: Merge Leads
- **Node Type**: Merge
- **Action**: Combine Instagram and LinkedIn leads
- **Output**: Single array of 50 leads

### Step 5: Create Google Sheet
- **Node Type**: Google Sheets (Create)
- **Action**: Create new spreadsheet
- **Name**: `Co-Build Leads - {{$now.format('YYYY-MM-DD')}}`
- **Headers**: name, profile_url, platform, business_type, geographic_match, tool_mentions, follower_count, description, scraped_at

### Step 6: Write Leads to Sheet
- **Node Type**: Google Sheets (Append)
- **Action**: Add all leads to the created sheet
- **Data Source**: Merged leads from Step 4

### Step 7: Generate Summary
- **Node Type**: Function/Code
- **Action**: Calculate statistics (total, by platform, by business type, etc.)
- **Output**: Summary object

### Step 8: Send Email Notification
- **Node Type**: Gmail (Send)
- **To**: info@buildwithstep.com
- **Subject**: `Co-Build Lead Generation Complete - {{$now.format('YYYY-MM-DD')}}`
- **Body**: Formatted summary with link to Google Sheet

## Edge Cases & Error Handling

### API Rate Limits (Firecrawl)
- **Issue**: Firecrawl has credit limits (900 credits available)
- **Detection**: HTTP 429 or credit exhausted errors
- **Response**:
  - Stop scraping gracefully
  - Save partial results to Sheet
  - Send notification with warning about incomplete results
  - **Next Action**: Migrate to Apify for sustainable weekly runs

### No Leads Found
- **Issue**: Search returns 0 qualifying leads
- **Detection**: Empty results array
- **Response**:
  - Send notification with "0 leads found" message
  - Include search parameters used
  - Suggest keyword adjustments

### Google Sheets Creation Fails
- **Issue**: OAuth expired or permission error
- **Detection**: Google API error
- **Response**:
  - Save leads to local JSON file as backup
  - Send error notification with JSON attachment
  - Request user to re-authenticate

### Gmail Send Fails
- **Issue**: Gmail API error or authentication issue
- **Detection**: Email send error
- **Response**:
  - Log error to workflow execution log
  - Save notification content to file
  - Workflow continues (leads still saved)

### Partial Results (< 50 leads)
- **Issue**: Couldn't find 50 qualifying leads
- **Detection**: Results array length < 50
- **Response**:
  - Proceed with available leads
  - Note in email notification: "Found X leads (target: 50)"
  - Continue workflow normally

## Success Criteria

✅ Workflow runs automatically every Sunday at 8:00 PM
✅ Scrapes both Instagram and LinkedIn
✅ Finds 50 qualified leads (or best effort)
✅ Creates new Google Sheet with all data
✅ Sends completion email with summary
✅ Completes within 30 minutes
✅ Uses ≤ 300 Firecrawl credits per run

## Future Improvements

### Phase 2 (Next Week): Migrate to Apify
- **Why**: Firecrawl credits insufficient for weekly runs
- **Action**: Replace Firecrawl tool with Apify tool
- **Benefit**: Sustainable free tier ($5/month credits)
- **Timeline**: Implement by [Next Sunday]

### Phase 3: Enhanced Filtering
- **Revenue Indicators**: Analyze engagement rates, follower growth
- **Tool Chaos Score**: Weighted score based on # of tools mentioned
- **Lead Quality Score**: Composite score to prioritize outreach

### Phase 4: Lead Enrichment
- **Email Finding**: Use Hunter.io or Apollo.io to find contact emails
- **Company Data**: Enrich with company size, founding date
- **Social Proof**: Count testimonials, client mentions

## Notes & Learnings

### 2024-02-09: Initial Setup
- Built workflow with Firecrawl API
- Firecrawl has limited credits (900 total available)
- Need to migrate to Apify for sustainability
- Instagram scraping requires public profiles only
- LinkedIn scraping limited without authentication

### Lessons Learned
- Always check API credit limits before committing to weekly automation
- Social media scraping has platform-specific restrictions
- Geographic filtering more effective with language-based keywords than location alone
- "Tool chaos" signals are surprisingly common (good for targeting!)
