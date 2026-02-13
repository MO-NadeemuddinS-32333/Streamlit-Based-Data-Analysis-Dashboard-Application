import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Simple Data Dashboard")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    st.write(df.head())

    st.subheader("Data Summary")
    st.write(df.describe())

    st.subheader("Filter Data")
    columns = df.columns.tolist()
    selected_column = st.selectbox("Select column to filter by", columns)
    unique_values = df[selected_column].unique()
    selected_value = st.selectbox("Select value", unique_values)

    filtered_df = df[df[selected_column] == selected_value]
    st.write(filtered_df)

    st.subheader("Pivot Table")
    pivot_filter = st.selectbox("Filter by (optional)", ["None"] + columns, key="pivot_filter")
    if pivot_filter != "None":
        filter_value = st.selectbox("Filter value", df[pivot_filter].unique(), key="filter_value")
        pivot_df = df[df[pivot_filter] == filter_value]
    else:
        pivot_df = df
    
    pivot_index = st.selectbox("Rows", columns, key="pivot_index")
    pivot_columns = st.selectbox("Columns", columns, key="pivot_columns")
    pivot_values = st.selectbox("Values", columns, key="pivot_values")
    pivot_aggfunc = st.selectbox("Aggregation", ["sum", "mean", "count", "min", "max"], key="pivot_agg")
    
    if st.button("Generate Pivot Table"):
        try:
            pivot_table = pd.pivot_table(pivot_df, index=pivot_index, columns=pivot_columns, 
                                        values=pivot_values, aggfunc=pivot_aggfunc)
            st.write(pivot_table)
        except Exception as e:
            st.error(f"Error creating pivot table: {e}")

    st.subheader("Plot Data")
    x_column = st.selectbox("Select x-axis column", columns)
    y_column = st.selectbox("Select y-axis column", columns)

    if st.button("Generate Plot"):
        st.line_chart(filtered_df.set_index(x_column)[y_column])

    st.subheader("Chart Types")
    chart_type = st.selectbox("Select chart type", ["Line", "Bar", "Scatter", "Histogram", "Box", "Area", "Heatmap", "3D Scatter"])
    
    chart_x = st.selectbox("Select x-axis", columns, key="chart_x")
    chart_y = st.selectbox("Select y-axis", columns, key="chart_y")
    
    if chart_type == "3D Scatter":
        chart_z = st.selectbox("Select z-axis", columns, key="chart_z")
    
    if st.button("Generate Chart"):
        if chart_type == "3D Scatter":
            fig = plt.figure(figsize=(10, 6))
            ax = fig.add_subplot(111, projection='3d')
            ax.scatter(filtered_df[chart_x], filtered_df[chart_y], filtered_df[chart_z])
            ax.set_xlabel(chart_x)
            ax.set_ylabel(chart_y)
            ax.set_zlabel(chart_z)
        else:
            fig, ax = plt.subplots(figsize=(10, 6))
            
            if chart_type == "Line":
                ax.plot(filtered_df[chart_x], filtered_df[chart_y])
            elif chart_type == "Bar":
                ax.bar(filtered_df[chart_x], filtered_df[chart_y])
            elif chart_type == "Scatter":
                ax.scatter(filtered_df[chart_x], filtered_df[chart_y])
            elif chart_type == "Histogram":
                ax.hist(filtered_df[chart_y], bins=20)
            elif chart_type == "Box":
                filtered_df.boxplot(column=chart_y, ax=ax)
            elif chart_type == "Area":
                ax.fill_between(range(len(filtered_df)), filtered_df[chart_y])
            elif chart_type == "Heatmap":
                numeric_df = filtered_df.select_dtypes(include=['number'])
                sns.heatmap(numeric_df.corr(), annot=True, ax=ax, cmap='coolwarm')
            
            ax.set_xlabel(chart_x)
            ax.set_ylabel(chart_y)
        
        ax.set_title(f"{chart_type} Chart")
        st.pyplot(fig)

    st.subheader("Pair Plot")
    if st.button("Generate Pair Plot"):
        numeric_df = df.select_dtypes(include=['number'])
        if not numeric_df.empty:
            fig = sns.pairplot(numeric_df)
            st.pyplot(fig)
        else:
            st.warning("No numeric columns available for pair plot")
else:
    st.write("Waiting on file upload...")
