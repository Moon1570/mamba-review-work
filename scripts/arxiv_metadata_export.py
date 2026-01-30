import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import urllib.parse

# 1. Define the Search Parameters
# The query uses arXiv's advanced search syntax (ti: Title, abs: Abstract, cat: Category)
# Note: The search terms need to be URL-encoded later.
# Categories: cs.CV (Computer Vision), cs.LG (Machine Learning), eess.IV (Image and Video Processing)
# Date range: 2015-01-01 to 2025-12-12
RAW_QUERY = '(ti:Mamba OR abs:Mamba OR abs:"state space model" OR abs:"selective state space") AND (abs:medical OR abs:"medical imaging" OR abs:segmentation OR abs:classification OR abs:diagnosis OR abs:CT OR abs:MRI OR abs:ultrasound) AND (cat:cs.CV OR cat:cs.LG OR cat:eess.IV) AND submittedDate:[20150101000000 TO 20251212235959]'
MAX_RESULTS_PER_REQUEST = 200  # ArXiv's official recommendation for max_results
MAX_TOTAL_RESULTS = 10000        # The API hard limit for a single search query
BASE_URL = "http://export.arxiv.org/api/query?"
OUTPUT_FILENAME = "arxiv_mamba_medical_cs_results.csv"

# 2. URL Encode the Query
# This converts spaces to '+', quotes to '%22', etc., which is required for the URL.
ENCODED_QUERY = urllib.parse.quote_plus(RAW_QUERY)

# 3. Pagination and Data Extraction Logic
all_records = []
start_index = 0

print(f"Starting search for: {RAW_QUERY}")

while start_index < MAX_TOTAL_RESULTS:
    # Construct the API Request URL
    query_url = (
        f"{BASE_URL}search_query={ENCODED_QUERY}&"
        f"start={start_index}&"
        f"max_results={MAX_RESULTS_PER_REQUEST}&"
        f"sortBy=submittedDate&sortOrder=descending"
    )
    
    print(f"  -> Fetching results {start_index} to {start_index + MAX_RESULTS_PER_REQUEST}...")

    try:
        # Make the request
        response = requests.get(query_url, timeout=10)
        response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)
        
        # Parse the XML Atom feed
        soup = BeautifulSoup(response.content, 'xml')
        entries = soup.find_all('entry')

        # Check for no more results
        if not entries:
            print("No more entries found. Stopping harvest.")
            break

        # Extract data from each entry
        for entry in entries:
            # Extract Authors
            authors = [author.find('name').text for author in entry.find_all('author')]
            
            # Extract Categories/Subjects
            categories = [cat['term'] for cat in entry.find_all('category')]

            # Extract Primary Link to Abstract Page
            abstract_link = entry.find('id').text
            
            # Extract PDF Link
            pdf_link = ""
            for link in entry.find_all('link'):
                if link.get('title') == 'pdf':
                    pdf_link = link.get('href')
                    break
                    
            # Store the record
            record = {
                'id': entry.find('id').text.split('/')[-1], # e.g., 2404.09311
                'published': entry.find('published').text,
                'updated': entry.find('updated').text,
                'title': entry.find('title').text.strip().replace('\n', ' '), # Clean up title
                'abstract': entry.find('summary').text.strip().replace('\n', ' '), # Clean up abstract
                'authors': '; '.join(authors), # Join authors with a semicolon
                'categories': ', '.join(categories),
                'primary_category': entry.find('primary_category')['term'],
                'abstract_link': abstract_link,
                'pdf_link': pdf_link,
            }
            all_records.append(record)

        # Update the index for the next request
        start_index += len(entries)
        
        # Implement a courteous delay to respect arXiv's rate limits
        time.sleep(3) 

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        print("Pausing and stopping for safety.")
        break
    except Exception as e:
        print(f"An unexpected parsing error occurred: {e}")
        break

# 4. Save the results to CSV
if all_records:
    df = pd.DataFrame(all_records)
    df.to_csv(OUTPUT_FILENAME, index=False, encoding='utf-8')
    print(f"\n✅ Export Complete! Saved {len(df)} records to **{OUTPUT_FILENAME}**")
else:
    print("\n⚠️ No records were found for the specified query.")