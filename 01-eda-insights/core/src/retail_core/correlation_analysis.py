def calculate_correlation(df, column_x, column_y):
    return df[column_x].corr(df[column_y])
