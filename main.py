import os
from src.scraper import scrape_books  # ✅ corrected import
from src.data_cleaner import clean_data

def main():
    print("🚀 Starting web scraping...")

    df = scrape_books(pages=2)  # ✅ use the working function
    print(f"📊 Scraped {len(df)} rows")
    print(df.head())

    if df.empty:
        print("⚠️ No data scraped! Check the site or selectors.")
        return

    try:
        df_clean = clean_data(df)
    except Exception as e:
        print(f"❌ Error during cleaning: {e}")
        print("👉 Columns available:", list(df.columns))
        return

    os.makedirs("data/processed", exist_ok=True)
    output_path = "data/processed/books_data.csv"
    df_clean.to_csv(output_path, index=False)
    print(f"✅ Data saved to {output_path}")

if __name__ == "__main__":
    main()
