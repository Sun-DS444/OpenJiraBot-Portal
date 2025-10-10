import pandas as pd
from psycopg2.extras import execute_values
from DALayer.DbAction import insertorupdate



def process_csv(uploaded_file,model):
    try:
        df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)
        if 'Summary' in df.columns:
            df.rename(columns={'Summary': 'Title'}, inplace=True)
        if 'Description' not in df.columns:
            df['Description'] = ''
        if 'TicketID' not in df.columns:
            df['TicketID'] = df.index.astype(str)
        if 'Status' not in df.columns:
            df['Status'] = 'Unknown'

        df = df.drop_duplicates(subset=['TicketID'])
        texts = (df['Title'].fillna('') + ' ' + df['Description'].fillna('')).tolist()
        embeddings = model.encode(texts, show_progress_bar=False)

        records = [
            (str(df.iloc[i]['TicketID']), str(df.iloc[i]['Title']), str(df.iloc[i]['Description']),
             str(df.iloc[i]['Status']), embeddings[i].tolist())
            for i in range(len(df))
        ]
        insertorupdate(records)
        return True,""
        st.sidebar.success("✅ Data stored successfully!")
    except Exception as e:
        return False,e
        st.sidebar.error(f"Upload error: {e}")