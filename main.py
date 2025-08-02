import csv
import argparse
import requests

from bs4 import BeautifulSoup

def fetch_tenders(max_tenders=100):
    base_url = 'https://m.b2b-center.ru/market/'

    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 10; Mobile) Safari/537.36'
    }

    page_size = 10
    tenders = []

    for offset in range(0, max_tenders, page_size):
        parameters = {
            'show': 'actual',
            'from_actual': offset
        } if offset > 0 else {'show': 'actual'}

        response = requests.get(base_url, params=parameters, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        sections = soup.select('section.auction')[:10] # последние 10 возвращает одни и те же тендеры

        for section in sections:
            url = section.get('data-url')
            title = section.select_one('h2.auction-title')
            desc = section.select_one('p.auction-desc')
            org = section.select_one('div.auction-org')
            times = section.select('time.strong')
        
            tenders.append({
                'title': title.text.strip(),
                'description': desc.text.strip(),
                'organizer': org.text.strip(),
                'deadline': times[0].text.strip(),
                'published': times[1].text.strip(),
                'link': url
            })

            if len(tenders) >= max_tenders:
                break
    
    return tenders

def save_to_csv(tenders, filename):
    with open(filename, 'w') as file:
        writer = csv.DictWriter(file, fieldnames=tenders[0].keys())
        writer.writeheader()
        writer.writerows(tenders)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max', type=int, default=100, help='Maximum number of tenders to fetch')
    parser.add_argument('--output', type=str, default='tenders.csv', help='Path to the output CSV file')
    args = parser.parse_args()

    tenders = fetch_tenders(args.max)
    save_to_csv(tenders, args.output)

if __name__ == '__main__':
    main()
