
import pandas as pd

def file_reader(file_uploaded):
    dataframes = []
    for file in file_uploaded:

        df = pd.read_csv(file)

        # Track original CSV file
        df["source_file"] = file.name

        dataframes.append(df)

    combined_df = pd.concat(
        dataframes,
        ignore_index=True
    )

    return combined_df

    # if file_uploaded is None:
    #     return None

    # df = pd.read_csv(file_uploaded)

    # return df
