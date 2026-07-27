from pathlib import Path
import pandas as pd 


DATA_PATH = Path('data/tickets.csv')
OUTPUT_PATH = Path('data/processed_tickets.csv')


def load_data(path: Path) -> pd.DataFrame:
    """ Load tickets from CSV """
    if not path.exists():
        raise FileNotFoundError(f'File not found: {path}')
    
    return pd.read_csv(path)


def clean_text(text: str) -> str:
    """ Prepare text for ml """
    if pd.isna(text):
        return ''
    
    text = str(text).lower().strip()
    text = " ".join(text.split())

    return text


def prepare_ticket_text(df: pd.DataFrame) -> pd.DataFrame:
    """ Prepare text column for ml"""
    df = df.copy() 

    df['title_clean'] = df['title'].apply(clean_text)
    df['description_clean'] = df['description'].apply(clean_text)

    df['text'] = df['title_clean'] + " " + df['description_clean']

    return df


def show_category_counts(df: pd.DataFrame) -> None:
    """ prints number of tickets per category """

    counts = df['category'].value_counts()
    print('\nTickets by category')
    print(counts)


def get_high_priority_tickets(df: pd.DataFrame) -> pd.DataFrame:
    """ returns only high priority tickets """

    return df[df['priority'] == 'high'] 

def save_data(df: pd.DataFrame, path: Path) -> None:
    """ Saves preprocessed data to CSV """
    
    df.to_csv(path, index=False)


def main() -> None:

    df = load_data(DATA_PATH)

    print("Original data:")
    print(df.head())

    processed_df = prepare_ticket_text(df)

    print("\nProcessed data:")
    print(processed_df[["id", "text", "category", "priority"]].head())

    show_category_counts(processed_df)

    high_priority = get_high_priority_tickets(processed_df)
    print('\nHigh priority tickets:')
    print(high_priority[['id', 'title', 'priority']])

    save_data(processed_df, OUTPUT_PATH)

    print(f"\nProcessed file saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
