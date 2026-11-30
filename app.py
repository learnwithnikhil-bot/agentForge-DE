import streamlit as st
import pandas as pd
import sys
import platform
from ingestion.ingestion_engine import (
    discover_csv_files,
    ingest_file
)

from ingestion.ingestion_history import (
    save_ingestion_run,
    get_ingestion_history
)

from generators.data_generator import (
    generate_customers,
    generate_products,
    generate_orders,
    validate_orders,
    save_datasets
)

# Application configuration
st.set_page_config(
    page_title="AgentForge DE",
    page_icon="⚡",
    layout="wide"
)

# Sidebar
st.sidebar.title("⚡ AgentForge DE")
st.sidebar.caption("Version 0.0.3")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Data Generation Studio",
        "Data Pipelines",
        "Data Quality",
        "Failure Laboratory",
        "Agent Skill Registry",
        "Evaluation Laboratory",
        "Observability"
    ]
)

# Initialize session state
if "generated_data" not in st.session_state:
    st.session_state.generated_data = None


# Overview page
if page == "Overview":

    st.title("⚡ AgentForge DE")

    st.subheader(
        "Data Engineering Intelligence Platform"
    )

    st.caption(
        "Build • Monitor • Investigate • Evaluate • Improve"
    )

    st.divider()

    st.header("Platform Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Data Pipelines", "0")
    col2.metric("Registered Skills", "0")
    col3.metric("Evaluations", "0")
    col4.metric("Incidents", "0")

    st.divider()

    st.header("System Environment")

    col1, col2, col3 = st.columns(3)

    col1.metric("Python", platform.python_version())
    col2.metric("Streamlit", st.__version__)
    col3.metric("Operating System", platform.system())

    st.code(sys.executable)

    st.divider()

    st.header("Development Milestone")

    st.success("Day 1: Application shell is running")

    st.info(
        "Day 2: Synthetic Data Generation Studio"
    )


# Data Generation Studio
elif page == "Data Generation Studio":

    st.title("Data Generation Studio")

    st.caption(
        "Generate synthetic e-commerce datasets "
        "for data engineering pipelines."
    )

    st.divider()

    st.header("Dataset Configuration")

    col1, col2, col3 = st.columns(3)

    with col1:
        customer_count = st.slider(
            "Customers",
            min_value=100,
            max_value=10000,
            value=1000,
            step=100
        )

    with col2:
        product_count = st.slider(
            "Products",
            min_value=100,
            max_value=2000,
            value=500,
            step=100
        )

    with col3:
        order_count = st.slider(
            "Orders",
            min_value=1000,
            max_value=100000,
            value=10000,
            step=1000
        )

    st.metric(
        "Total Planned Records",
        customer_count + product_count + order_count
    )

    # Generate datasets
    if st.button(
        "Generate Dataset",
        type="primary"
    ):

        with st.spinner("Generating and validating datasets..."):

            customers = generate_customers(customer_count)

            products = generate_products(product_count)

            orders = generate_orders(
                order_count,
                customers,
                products
            )

            validation_results = validate_orders(
                customers,
                products,
                orders
            )

            # Evaluate validation rules
            validation_passed = (
                validation_results["total_orders"] == order_count
                and validation_results["unique_order_ids"] == order_count
                and all(
                    value == 0
                    for key, value in validation_results.items()
                    if key not in [
                        "total_orders",
                        "unique_order_ids"
                    ]
                )
            )

            # Save only if validation passes
            output_dir = None

            if validation_passed:

                output_dir = save_datasets(
                    customers,
                    products,
                    orders
                )

            # Store generated data in session state
            st.session_state.generated_data = {
                "customers": customers,
                "products": products,
                "orders": orders,
                "validation_results": validation_results,
                "validation_passed": validation_passed,
                "output_dir": output_dir,
                "expected_orders": order_count
            }

    # Display generated datasets
    if st.session_state.generated_data is not None:

        data = st.session_state.generated_data

        customers = data["customers"]
        products = data["products"]
        orders = data["orders"]

        validation_results = data["validation_results"]

        st.divider()

        if data["validation_passed"]:

            st.success(
                "Datasets generated, validated "
                "and saved successfully!"
            )

        else:

            st.error(
                "Data quality validation failed. "
                "Datasets were not saved."
            )

        # Generated record metrics
        st.header("Generation Results")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Customers",
            f"{len(customers):,}"
        )

        col2.metric(
            "Products",
            f"{len(products):,}"
        )

        col3.metric(
            "Orders",
            f"{len(orders):,}"
        )

        col4.metric(
            "Total Records",
            f"{len(customers) + len(products) + len(orders):,}"
        )

        st.divider()

        # Dataset previews
        st.header("Dataset Explorer")

        tab1, tab2, tab3 = st.tabs(
            [
                "Customers",
                "Products",
                "Orders"
            ]
        )

        with tab1:

            st.caption(
                f"Total customer records: {len(customers):,}"
            )

            st.dataframe(
                customers.head(100),
                hide_index=True
            )

        with tab2:

            st.caption(
                f"Total product records: {len(products):,}"
            )

            st.dataframe(
                products.head(100),
                hide_index=True
            )

        with tab3:

            st.caption(
                f"Total order records: {len(orders):,}"
            )

            st.dataframe(
                orders.head(100),
                hide_index=True
            )

        st.divider()

        # Data quality validation
        st.header("Data Quality Validation")

        validation_rows = []

        for rule, actual in validation_results.items():

            if rule in [
                "total_orders",
                "unique_order_ids"
            ]:

                expected = data["expected_orders"]

            else:

                expected = 0

            validation_rows.append(
                {
                    "Validation Rule": rule,
                    "Expected": expected,
                    "Actual": actual,
                    "Status": (
                        "PASS"
                        if actual == expected
                        else "FAIL"
                    )
                }
            )

        validation_df = pd.DataFrame(validation_rows)

        passed_rules = (
            validation_df["Status"] == "PASS"
        ).sum()

        total_rules = len(validation_df)

        pass_rate = (
            passed_rules / total_rules
        ) * 100

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Validation Rules",
            total_rules
        )

        col2.metric(
            "Passed Rules",
            passed_rules
        )

        col3.metric(
            "Pass Rate",
            f"{pass_rate:.1f}%"
        )

        st.dataframe(
            validation_df,
            hide_index=True
        )

        st.divider()
        # Business Analytics
        st.header("Business Analytics")
        st.caption("Insights from generated synthetic datasets")

        if data["validation_passed"]:

            # Business KPIs
            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Synthetic Revenue",
                f"${orders['total_amount'].sum():,.2f}"
            )

            col2.metric(
                "Average Order Value",
                f"${orders['total_amount'].mean():,.2f}"
            )

            col3.metric(
                "Units Sold",
                f"{orders['quantity'].sum():,}"
            )

            col4.metric(
                "Active Customers",
                f"{orders['customer_id'].nunique():,}"
            )

            st.divider()

            # Product and order integration
            enriched_orders = orders.merge(
                products[["product_id", "category"]],
                on="product_id",
                how="left",
                validate="many_to_one"
            )

            # Category analytics
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Product Category Distribution")

                category_counts = products[
                    "category"
                ].value_counts()

                st.bar_chart(category_counts)

            with col2:
                st.subheader("Revenue by Category")

                category_revenue = enriched_orders.groupby(
                    "category"
                )["total_amount"].sum()

                st.bar_chart(category_revenue)

            # Time-series analytics
            time_series = orders.copy()

            time_series["order_date"] = pd.to_datetime(
                time_series["order_date"]
            )

            time_series = time_series.set_index(
                "order_date"
            ).sort_index()

            daily_orders = time_series.resample("D").size()

            monthly_revenue = time_series[
                "total_amount"
            ].resample("MS").sum()

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Daily Order Trends")
                st.line_chart(daily_orders)

            with col2:
                st.subheader("Monthly Revenue")
                st.line_chart(monthly_revenue)

            # Customer analytics
            st.subheader("Top 10 Customer Countries")

            country_counts = customers[
                "country"
            ].value_counts().head(10)

            st.bar_chart(country_counts)

            st.divider()

            # CSV downloads
            st.header("Download Datasets")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.download_button(
                    label="Download Customers CSV",
                    data=customers.to_csv(index=False),
                    file_name="customers.csv",
                    mime="text/csv"
                )

            with col2:
                st.download_button(
                    label="Download Products CSV",
                    data=products.to_csv(index=False),
                    file_name="products.csv",
                    mime="text/csv"
                )

            with col3:
                st.download_button(
                    label="Download Orders CSV",
                    data=orders.to_csv(index=False),
                    file_name="orders.csv",
                    mime="text/csv"
                )

        else:
            st.warning(
                "Analytics unavailable because validation failed."
            )

        st.divider()

        # Storage information
        st.header("Raw Data Storage")

        if data["output_dir"] is not None:

            st.success("CSV files saved successfully.")

            st.code(str(data["output_dir"]))

            st.write("customers.csv")
            st.write("products.csv")
            st.write("orders.csv")

        else:

            st.warning(
                "Datasets were not saved because "
                "validation failed."
            )

elif page == "Data Pipelines":

    st.title("🚀 Data Ingestion Engine")

    st.caption(
        "Batch processing, schema validation, "
        "data quarantine and execution monitoring"
    )

    st.divider()

    st.header("Pipeline Configuration")

    csv_files = discover_csv_files()

    datasets = {
        file.stem: file
        for file in csv_files
    }

    col1, col2 = st.columns(2)

    with col1:
        selected_datasets = st.multiselect(
            "Select Datasets",
            options=list(datasets.keys()),
            default=list(datasets.keys())
        )

    with col2:
        batch_size = st.select_slider(
            "Batch Size",
            options=[100, 500, 1000, 2000, 5000],
            value=1000
        )

    if st.button(
        "🚀 Execute Ingestion Pipeline",
        type="primary",
        disabled=not selected_datasets
    ):

        results = []

        progress = st.progress(0)

        for index, dataset in enumerate(selected_datasets):

            try:
                result = ingest_file(
                    datasets[dataset],
                    batch_size=batch_size
                )

                if "run_id" in result:
                    save_ingestion_run(result)

                results.append(result)

            except Exception as error:

                results.append({
                    "dataset": dataset,
                    "status": "FAILED",
                    "error": str(error)
                })

            progress.progress(
                (index + 1) / len(selected_datasets)
            )

        st.session_state["ingestion_results"] = results

    results = st.session_state.get(
        "ingestion_results", []
    )

    if results:

        st.divider()

        st.header("Latest Execution Results")

        total = sum(
            result.get("total_records", 0)
            for result in results
        )

        accepted = sum(
            result.get("accepted_records", 0)
            for result in results
        )

        rejected = sum(
            result.get("rejected_records", 0)
            for result in results
        )

        acceptance_rate = (
            accepted / total * 100
            if total else 0
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Processed Records", f"{total:,}")
        col2.metric("Accepted Records", f"{accepted:,}")
        col3.metric("Rejected Records", f"{rejected:,}")
        col4.metric("Acceptance Rate", f"{acceptance_rate:.2f}%")

        st.subheader("Dataset Execution Status")

        for result in results:

            dataset = result["dataset"]
            status = result["status"]

            if status == "SUCCESS":
                st.success(f"{dataset.upper()} — SUCCESS")

            elif status == "PARTIAL_SUCCESS":
                st.warning(f"{dataset.upper()} — PARTIAL SUCCESS")

            else:
                st.error(f"{dataset.upper()} — FAILED")

        results_df = pd.DataFrame(results)

        st.dataframe(
            results_df,
            hide_index=True,
            use_container_width=True
        )

        st.divider()

        st.header("Execution Analytics")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Accepted vs Rejected")

            if {
                "accepted_records",
                "rejected_records"
            }.issubset(results_df.columns):

                st.bar_chart(
                    results_df.set_index("dataset")[
                        ["accepted_records", "rejected_records"]
                    ].fillna(0)
                )

        with col2:

            st.subheader("Processing Throughput")

            if "throughput_records_per_second" in results_df:

                st.bar_chart(
                    results_df.set_index("dataset")[
                        "throughput_records_per_second"
                    ].fillna(0)
                )

        st.subheader("Quarantine Explorer")

        quarantine_found = False

        for result in results:

            quarantine_file = result.get("quarantine_file")

            if quarantine_file:

                quarantine_found = True

                with st.expander(
                    f"Rejected Records — {result['dataset']}"
                ):

                    rejected_df = pd.read_csv(quarantine_file)

                    st.dataframe(
                        rejected_df,
                        hide_index=True
                    )

                    st.download_button(
                        "Download Rejected Records",
                        rejected_df.to_csv(index=False),
                        file_name=f"{result['dataset']}_rejected.csv",
                        mime="text/csv",
                        key=result["run_id"]
                    )

        if not quarantine_found:
            st.success("No quarantined records in this execution.")

    st.divider()

    st.header("Persistent Execution History")

    history = get_ingestion_history()

    if history:

        history_df = pd.DataFrame(history)

        col1, col2, col3 = st.columns(3)

        col1.metric("Historical Executions", len(history_df))

        col2.metric(
            "Successful Executions",
            int((history_df["status"] == "SUCCESS").sum())
        )

        col3.metric(
            "Partial or Failed Executions",
            int((history_df["status"] != "SUCCESS").sum())
        )

        st.dataframe(
            history_df,
            hide_index=True,
            use_container_width=True
        )

    else:
        st.info("No execution history available.")

# Other modules
else:

    st.title(page)

    st.warning("Module not initialized")

    st.info(
        "This module will be implemented "
        "in an upcoming development milestone."
    )


# Footer
st.sidebar.divider()
st.sidebar.caption("AgentForge DE | Development Build")