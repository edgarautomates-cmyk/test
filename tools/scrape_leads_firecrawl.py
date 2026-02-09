#!/usr/bin/env python3
"""
Lead Scraping Tool using Firecrawl API

Scrapes Instagram and LinkedIn profiles based on search criteria.
Filters for coaches, consultants, and service providers in Riga/Latvia.

Usage:
    python scrape_leads_firecrawl.py --platform [instagram|linkedin] --keywords "coach,consultant" --max-leads 50
"""

import os
import sys
import json
import argparse
import requests
from typing import List, Dict, Optional
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv()

FIRECRAWL_API_KEY = os.getenv('FIRECRAWL_API_KEY')
FIRECRAWL_API_URL = 'https://api.firecrawl.dev/v0'

# Target keywords for identifying coaches/consultants
TARGET_KEYWORDS = [
    # English
    'coach', 'coaching', 'consultant', 'consulting', 'mentor', 'mentoring',
    'agency', 'service provider', 'course creator', 'trainer',
    # Latvian
    'koučs', 'konsultants', 'apmācība', 'mentors',
    # Russian
    'коуч', 'консультант', 'наставник', 'тренер', 'эксперт'
]

# Tools that indicate "tool chaos"
TOOL_CHAOS_INDICATORS = [
    'calendly', 'linktree', 'stripe', 'systeme.io', 'whatsapp',
    'typeform', 'zoom', 'kajabi', 'teachable', 'gumroad',
    'notion', 'airtable', 'zapier', 'mailchimp'
]

# Geographic indicators
GEO_KEYWORDS = [
    'riga', 'latvia', 'latvija', 'рига', 'латвия'
]


def scrape_url(url: str) -> Optional[Dict]:
    """
    Scrape a single URL using Firecrawl API.

    Args:
        url: The URL to scrape

    Returns:
        Dictionary with scraped content or None if failed
    """
    headers = {
        'Authorization': f'Bearer {FIRECRAWL_API_KEY}',
        'Content-Type': 'application/json'
    }

    payload = {
        'url': url,
        'pageOptions': {
            'includeHtml': False,
            'onlyMainContent': True
        }
    }

    try:
        response = requests.post(
            f'{FIRECRAWL_API_URL}/scrape',
            headers=headers,
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error scraping {url}: {str(e)}", file=sys.stderr)
        return None


def extract_profile_data(scraped_data: Dict, platform: str) -> Optional[Dict]:
    """
    Extract relevant lead information from scraped profile data.

    Args:
        scraped_data: Raw data from Firecrawl
        platform: 'instagram' or 'linkedin'

    Returns:
        Structured lead data or None if doesn't match criteria
    """
    if not scraped_data or 'data' not in scraped_data:
        return None

    content = scraped_data['data'].get('markdown', '').lower()
    metadata = scraped_data['data'].get('metadata', {})

    # Check if profile matches target keywords
    has_target_keyword = any(keyword.lower() in content for keyword in TARGET_KEYWORDS)
    if not has_target_keyword:
        return None

    # Check geographic relevance
    has_geo_indicator = any(geo.lower() in content for geo in GEO_KEYWORDS)

    # Check for tool chaos indicators (bonus, not required)
    tool_mentions = [tool for tool in TOOL_CHAOS_INDICATORS if tool.lower() in content]

    # Determine business type
    business_type = "Unknown"
    if any(word in content for word in ['coach', 'coaching', 'коуч', 'koučs']):
        business_type = "Coach"
    elif any(word in content for word in ['consultant', 'consulting', 'консультант', 'konsultants']):
        business_type = "Consultant"
    elif any(word in content for word in ['agency', 'агентство']):
        business_type = "Agency"
    elif any(word in content for word in ['mentor', 'наставник', 'mentors']):
        business_type = "Mentor"

    # Extract basic info
    lead = {
        'name': metadata.get('title', 'Unknown'),
        'profile_url': metadata.get('sourceURL', ''),
        'platform': platform,
        'business_type': business_type,
        'geographic_match': has_geo_indicator,
        'tool_mentions': tool_mentions,
        'follower_count': extract_follower_count(content, platform),
        'description': metadata.get('description', '')[:200],  # First 200 chars
        'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S')
    }

    return lead


def extract_follower_count(content: str, platform: str) -> Optional[str]:
    """
    Extract follower/connection count from content.

    Args:
        content: Profile content text
        platform: 'instagram' or 'linkedin'

    Returns:
        Follower count as string or None
    """
    import re

    if platform == 'instagram':
        # Look for patterns like "1.2K followers", "5000 followers"
        pattern = r'([\d,\.]+[kKmM]?)\s*followers?'
    else:  # linkedin
        # Look for patterns like "500+ connections", "2000 connections"
        pattern = r'([\d,\.]+\+?)\s*connections?'

    match = re.search(pattern, content)
    if match:
        return match.group(1)

    return None


def scrape_search_results(platform: str, search_url: str) -> List[str]:
    """
    Scrape search results page to extract profile URLs.

    Args:
        platform: 'instagram' or 'linkedin'
        search_url: URL of search results page

    Returns:
        List of profile URLs
    """
    scraped = scrape_url(search_url)
    if not scraped or 'data' not in scraped:
        return []

    content = scraped['data'].get('markdown', '')

    # Extract profile URLs based on platform
    import re
    if platform == 'instagram':
        pattern = r'https?://(?:www\.)?instagram\.com/([a-zA-Z0-9._]+)/?'
    else:  # linkedin
        pattern = r'https?://(?:www\.)?linkedin\.com/in/([a-zA-Z0-9-]+)/?'

    urls = re.findall(pattern, content)
    # Deduplicate and format
    unique_urls = list(set(urls))

    if platform == 'instagram':
        return [f'https://www.instagram.com/{username}/' for username in unique_urls]
    else:
        return [f'https://www.linkedin.com/in/{username}/' for username in unique_urls]


def scrape_leads(platform: str, keywords: List[str], max_leads: int = 50) -> List[Dict]:
    """
    Main function to scrape leads from a platform.

    Args:
        platform: 'instagram' or 'linkedin'
        keywords: List of search keywords
        max_leads: Maximum number of leads to collect

    Returns:
        List of lead dictionaries
    """
    leads = []

    print(f"Starting lead scraping on {platform}...")
    print(f"Target: {max_leads} leads")
    print(f"Keywords: {', '.join(keywords)}")

    # Build search URLs based on platform
    search_urls = []

    if platform == 'instagram':
        # Instagram hashtag search
        for keyword in keywords:
            search_urls.append(f'https://www.instagram.com/explore/tags/{keyword}/')
    else:  # linkedin
        # LinkedIn search (Note: This may require authentication)
        for keyword in keywords:
            search_query = f"{keyword} Riga Latvia"
            search_urls.append(
                f'https://www.linkedin.com/search/results/people/?keywords={search_query.replace(" ", "%20")}'
            )

    # Collect profile URLs from search results
    all_profile_urls = []
    for search_url in search_urls[:3]:  # Limit to first 3 search pages to conserve credits
        print(f"Scraping search results: {search_url}")
        profile_urls = scrape_search_results(platform, search_url)
        all_profile_urls.extend(profile_urls)
        time.sleep(2)  # Rate limiting

        if len(all_profile_urls) >= max_leads * 2:  # Get extra for filtering
            break

    print(f"Found {len(all_profile_urls)} potential profiles")

    # Scrape individual profiles
    for i, profile_url in enumerate(all_profile_urls[:max_leads * 2], 1):
        if len(leads) >= max_leads:
            break

        print(f"Scraping profile {i}/{min(len(all_profile_urls), max_leads * 2)}: {profile_url}")

        scraped = scrape_url(profile_url)
        if scraped:
            lead = extract_profile_data(scraped, platform)
            if lead:
                leads.append(lead)
                print(f"  ✓ Lead captured: {lead['name']} ({lead['business_type']})")
            else:
                print(f"  ✗ Profile doesn't match criteria")

        time.sleep(2)  # Rate limiting

    print(f"\n✅ Scraping complete! Collected {len(leads)} leads")
    return leads


def main():
    parser = argparse.ArgumentParser(description='Scrape leads using Firecrawl')
    parser.add_argument('--platform', choices=['instagram', 'linkedin'], required=True,
                        help='Platform to scrape')
    parser.add_argument('--keywords', type=str, required=True,
                        help='Comma-separated search keywords')
    parser.add_argument('--max-leads', type=int, default=50,
                        help='Maximum number of leads to collect')
    parser.add_argument('--output', type=str, default='.tmp/leads.json',
                        help='Output file path')

    args = parser.parse_args()

    # Validate API key
    if not FIRECRAWL_API_KEY:
        print("Error: FIRECRAWL_API_KEY not found in .env file", file=sys.stderr)
        sys.exit(1)

    # Parse keywords
    keywords = [k.strip() for k in args.keywords.split(',')]

    # Scrape leads
    leads = scrape_leads(args.platform, keywords, args.max_leads)

    # Save to file
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(leads, f, indent=2, ensure_ascii=False)

    print(f"\n💾 Results saved to: {args.output}")
    print(f"📊 Summary:")
    print(f"   - Total leads: {len(leads)}")

    # Count by business type
    business_types = {}
    for lead in leads:
        bt = lead['business_type']
        business_types[bt] = business_types.get(bt, 0) + 1

    for bt, count in business_types.items():
        print(f"   - {bt}: {count}")


if __name__ == '__main__':
    main()
