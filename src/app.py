import streamlit as st
from retriever import retrieve_context
from generator import generate_report

def main():
    st.set_page_config(page_title="PRA COREP Assistant", page_icon="🏦")
    
    st.title("🏦 PRA COREP Reporting Assistant")
    st.markdown("### LLM-assisted regulatory reporting prototype")

    with st.sidebar:
        st.header("Settings")
        st.info("Prototype Mode: Uses mock data and local rules.")

    query = st.text_area("Describe your reporting scenario or ask a question:")

    if st.button("Generate Report Extract"):
        if query:
            st.subheader("Retrieval")
            with st.spinner("Retrieving PRA Rules..."):
                context = retrieve_context(query)
                for item in context:
                    with st.expander(item["source"]):
                        st.write(item["text"])
            
            st.subheader("Generation")
            with st.spinner("Generating Report..."):
                reasoning, df = generate_report(query, context)
                st.markdown(f"**Reasoning:** {reasoning}")
                st.table(df)
                
        else:
            st.warning("Please enter a query.")

if __name__ == "__main__":
    main()
