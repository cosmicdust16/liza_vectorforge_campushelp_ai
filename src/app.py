import streamlit as st
import requests #Sends HTTP requests to FastAPI.

# FastAPI endpoint from Stage 3
API_URL = "http://localhost:8000/ask"

SEARCH_MODES = {
    "No RAG (Vanilla LLM)": "none",
    "Keyword Search": "keyword",
    "Semantic Search": "semantic",
    "Hybrid Search": "hybrid",
}

st.set_page_config(
    page_title="CampusHelp AI", #browser tab title
    layout="centered", #Keeps the content in a centered layout instead of stretching it across the entire screen.
)
st.title("CampusHelp AI")
st.write("Ask questions about the NITK campus from the handbook. Choose a search mode.")
st.divider() #Creates a horizontal dividing line.

search_mode_label = st.radio(
    "Search Mode",
    options=list(SEARCH_MODES.keys()),
    horizontal=False,
)

question = st.text_area(
    "Enter your question",
    placeholder="For example: What is the minimum attendance required?",
    height=100,
)

if st.button("Ask", type="primary", use_container_width=True):
    if not question.strip(): #strip removes spaces from beginning & end
        st.warning("Please enter a question before clicking Ask.")
    else:
        payload = {
            "query": question.strip(),
            "search_mode": SEARCH_MODES[search_mode_label],
        }
        with st.spinner("CampusHelp AI is thinking..."): #loading animation
        #Send the request to FastAPI
            try:
                response = requests.post(API_URL, json=payload, timeout=120)
                #requests.post() - Sends an HTTP POST request to the backend.
                response.raise_for_status()#Checks whether the HTTP request succeeded.
                #If the backend returns an HTTP error status, this raises an exception
                result = response.json() #backend returns JSOn .This converts JSON to Python object, usually dict
                answer = result.get("answer")
                sources = result.get("sources")

                st.subheader("LLM's Answer")
                if answer is not None:
                    st.markdown(answer) #md supports formatting, which the llm might use
                else:
                    st.warning("Couldn't find an answer field in its JSON. The response structure is below.")
                    st.json(result) #for debugging

                with st.expander("View Retrieved Sources", expanded=False): #collapsable panel, expandale-if panel starts open
                    if SEARCH_MODES[search_mode_label] == "none": #vanilla llm
                        st.info("No retrieval was performed in No RAG mode.")
                    elif not sources: #no sources returned
                        st.info("The backend did not return any source chunks.Check that /ask includes the retrieved chunks in its JSON response.")
                    else:
                        for index, source in enumerate(sources, start=1):
                            chunk_id = source.get("id")
                            chunk_text = source.get("text")
                            st.markdown(f"**{chunk_id}**")
                            if chunk_text is not None:
                                st.write(chunk_text)
                            else:
                                st.json(source)
                            if index < len(sources): #no need for a divider after the last source 
                                st.divider()
            except requests.exceptions.ConnectionError: #Backend connection failure
                st.error("Could not connect to the backend. Make sure FastAPI is running at http://localhost:8000.")
            except requests.exceptions.Timeout: #timeout
                st.error("The backend took too long to respond. Please try again.")
            except requests.exceptions.HTTPError as error: #http error
                st.error(f"The backend returned an HTTP error: {error}")
            except ValueError: #invalid json
                st.error("The backend response was not valid JSON.")
            except requests.exceptions.RequestException as error: #other request errors
                st.error(f"Request failed: {error}")
