
import requests
import pandas as pd
from bs4 import BeautifulSoup

def fetch_agriculture_officers(source_url, taluk_name=""):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
        }

        response = requests.get(
            source_url,
            headers=headers,
            timeout=25
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        all_rows = []

        for table in soup.find_all("table"):
            rows = table.find_all("tr")

            if not rows:
                continue

            headers_row = [
                cell.get_text(" ", strip=True)
                for cell in rows[0].find_all(["th", "td"])
            ]

            for row in rows[1:]:
                cells = [
                    cell.get_text(" ", strip=True)
                    for cell in row.find_all(["th", "td"])
                ]

                if len(cells) != len(headers_row):
                    continue

                record = dict(zip(headers_row, cells))

                if any(record.values()):
                    all_rows.append(record)

        if not all_rows:
            return None, "No officer records found on the source website."

        df = pd.DataFrame(all_rows)

        if taluk_name.strip():
            searchable = df.astype(str).agg(" ".join, axis=1)

            matched = searchable.str.contains(
                taluk_name.strip(),
                case=False,
                regex=False
            )

            filtered_df = df[matched]

            if not filtered_df.empty:
                df = filtered_df

        return df, None

    except requests.exceptions.Timeout:
        return None, "The source website took too long to respond."

    except requests.exceptions.RequestException as e:
        return None, f"Website connection failed: {e}"

    except Exception as e:
        return None, f"Data extraction failed: {e}"
