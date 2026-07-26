import streamlit as st
from graph import graph

# ======================================================
# PAGE CONFIGURATION
# ======================================================
st.set_page_config(
    page_title="AI Support Ticket Analyzer",
    page_icon="🎫",
    layout="wide"
)

st.title("🎫 AI Support Ticket Analyzer")
st.caption(
    "Analyze customer support tickets using LangGraph + AI Specialists + RAG + Human Review"
)

# ======================================================
# SIDEBAR
# ======================================================
with st.sidebar:

    st.header("📌 Workflow")

    st.markdown("""
### AI Workflow

1. 🏷 Categorize Ticket
2. 😊 Analyze Sentiment
3. ⚡ Assess Urgency
4. 🤖 Route to Specialist Agent
5. 📚 Retrieve Relevant Knowledge (RAG)
6. 📝 Generate AI Response
7. 👨 Human Review (if required)
8. ✅ Final Customer Response
""")

    st.divider()

    if st.button("🆕 New Ticket", use_container_width=True):

        for key in [
            "analysis_done",
            "needs_review",
            "result",
            "snapshot",
            "ticket_text"
        ]:
            st.session_state.pop(key, None)

        st.rerun()

# ======================================================
# SESSION STATE
# ======================================================
if "config" not in st.session_state:
    st.session_state.config = {
        "configurable": {
            "thread_id": "support-001"
        }
    }

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "needs_review" not in st.session_state:
    st.session_state.needs_review = False

if "result" not in st.session_state:
    st.session_state.result = None

if "snapshot" not in st.session_state:
    st.session_state.snapshot = None

if "ticket_text" not in st.session_state:
    st.session_state.ticket_text = ""
    
    
# ======================================================
# TICKET INPUT
# ======================================================
ticket = st.text_area(
    label="Enter your support ticket",
    value=st.session_state.ticket_text,
    height=180,
    placeholder="""
Example:
I was charged twice for my monthly subscription.
The duplicate charge appeared yesterday.
Please refund the extra payment.
"""
)

# ======================================================
# ANALYZE BUTTON
# ======================================================
if st.button("🚀 Analyze Ticket", use_container_width=True):

    if not ticket.strip():
        st.warning("Please enter a support ticket.")
        st.stop()

    # Save ticket
    st.session_state.ticket_text = ticket

    # Initial Graph State
    initial_state = {
        "ticket": ticket,
        "responses": {}
    }

    progress = st.empty()

    with st.spinner("Analyzing support ticket..."):

        progress.info("🏷 Categorizing ticket...")

        graph.invoke(
            initial_state,
            config=st.session_state.config
        )

        progress.info("🤖 Running specialist agents...")

        snapshot = graph.get_state(
            st.session_state.config
        )

    progress.success("✅ Analysis completed!")

    # Human review required?
    if snapshot.next:

        st.session_state.snapshot = snapshot
        st.session_state.needs_review = True
        st.session_state.analysis_done = False

    else:

        st.session_state.result = snapshot.values
        st.session_state.analysis_done = True
        st.session_state.needs_review = False

    st.rerun()
    # ======================================================
# HUMAN REVIEW
# ======================================================
if st.session_state.needs_review:

    snapshot = st.session_state.snapshot

    st.divider()

    st.header("🧑 Human Review")

    st.warning(
        "The AI confidence is below the required threshold. "
        "Please review the generated response before sending it to the customer."
    )

    confidence = float(snapshot.values["overall_confidence"])

    col1, col2 = st.columns([1, 3])

    with col1:
        st.metric(
            "Confidence",
            f"{confidence*100:.1f}%"
        )

    with col2:
        st.progress(confidence)

    st.subheader("🤖 AI Generated Response")

    st.info(snapshot.values["final_response"])

    reviewed_response = st.text_area(
        "Edit the response if needed",
        value=snapshot.values["final_response"],
        height=220
    )

    if st.button(
        "✅ Approve & Continue",
        use_container_width=True
    ):

        graph.update_state(
            st.session_state.config,
            {
                "review_feedback": reviewed_response
            }
        )

        with st.spinner("Applying human review..."):

            graph.invoke(
                None,
                config=st.session_state.config
            )

            snapshot = graph.get_state(
                st.session_state.config
            )

        st.session_state.result = snapshot.values
        st.session_state.analysis_done = True
        st.session_state.needs_review = False
        st.session_state.snapshot = None

        st.success("Review completed successfully!")

        st.rerun()
        
    # ======================================================
# FINAL RESULTS
# ======================================================
if st.session_state.analysis_done:

    result = st.session_state.result

    st.divider()

    st.header("📋 Ticket Analysis")

    # --------------------------------------------------
    # Customer Ticket
    # --------------------------------------------------
    st.subheader("📝 Customer Ticket")

    st.info(result["ticket"])

    st.write("")

    # --------------------------------------------------
    # Analysis Metrics
    # --------------------------------------------------
    col1, col2, col3, col4 = st.columns(4)

    # Category
    with col1:

        categories = result["categories"]

        if isinstance(categories, list):
            categories = ", ".join(categories)

        st.metric(
            "Category",
            categories
        )

    # Urgency
    with col2:

        urgency = result["urgency"]

        st.metric(
            "Urgency",
            urgency
        )

        urgency_lower = urgency.lower()

        if urgency_lower == "high":
            st.error("🔴 High Priority")

        elif urgency_lower == "medium":
            st.warning("🟡 Medium Priority")

        else:
            st.success("🟢 Low Priority")

    # Sentiment
    with col3:

        sentiment = result["sentiment"]

        st.metric(
            "Sentiment",
            sentiment
        )

    # Resolution Status
    with col4:

        st.metric(
            "Status",
            result["resolution_status"]
        )

    # --------------------------------------------------
    # Ticket Summary
    # --------------------------------------------------
    st.divider()

    st.subheader("📄 AI Ticket Summary")

    st.success(result["summary"])
    
    
    # ======================================================
    # SPECIALIST AGENTS
    # ======================================================
    st.divider()

    st.subheader("🤖 Specialist Agents")

    st.write(
        "**Agents Used:**",
        ", ".join(
            agent.upper()
            for agent in result["responses"].keys()
        )
    )

    # ---------------------------------------------
    # Display each specialist agent
    # ---------------------------------------------
    for agent, response in result["responses"].items():

        confidence = float(
            response.get("confidence", 0.0)
        )

        with st.expander(
            f"🤖 {agent.title()} Agent",
            expanded=False
        ):

            # -----------------------------------------
            # AI Response
            # -----------------------------------------
            st.markdown("### 💬 AI Response")

            st.write(
                response.get("response", "")
            )

            st.progress(confidence)

            st.metric(
                "Confidence",
                f"{confidence * 100:.1f}%"
            )

            # -----------------------------------------
            # Retrieved Sources (RAG)
            # -----------------------------------------
            retrieved_docs = response.get(
                "retrieved_docs",
                []
            )

            st.divider()

            st.subheader("📚 Retrieved Sources")

            if retrieved_docs:

                for i, doc in enumerate(
                    retrieved_docs,
                    start=1
                ):

                    metadata = doc.get(
                        "metadata",
                        {}
                    )

                    with st.expander(
                        f"📄 Source {i}"
                    ):

                        col1, col2 = st.columns(2)

                        with col1:
                            st.metric(
                                "Queue",
                                metadata.get(
                                    "queue",
                                    "N/A"
                                )
                            )

                        with col2:
                            st.metric(
                                "Language",
                                metadata.get(
                                    "language",
                                    "N/A"
                                )
                            )

                        if metadata:

                            st.markdown(
                                "#### Metadata"
                            )

                            st.json(metadata)

                        st.markdown(
                            "#### Retrieved Context"
                        )

                        st.code(
                            doc.get(
                                "page_content",
                                ""
                            ),
                            language="text"
                        )

            else:

                st.info(
                    "No retrieved sources available."
                )
        # ======================================================
    # OVERALL CONFIDENCE
    # ======================================================
    st.divider()

    overall_confidence = float(
        result.get("overall_confidence", 0.0)
    )

    st.subheader("📊 Overall AI Confidence")

    col1, col2 = st.columns([1, 4])

    with col1:
        st.metric(
            "Confidence",
            f"{overall_confidence * 100:.1f}%"
        )

    with col2:
        st.progress(overall_confidence)

    # ======================================================
    # FINAL CUSTOMER RESPONSE
    # ======================================================
    st.divider()

    st.subheader("💬 Final Customer Response")

    with st.chat_message("assistant"):
        st.write(
            result.get(
                "final_response",
                "No response generated."
            )
        )

    # ======================================================
    # DOWNLOAD RESPONSE
    # ======================================================
    st.download_button(
        label="📥 Download Response",
        data=result.get(
            "final_response",
            ""
        ),
        file_name="customer_response.txt",
        mime="text/plain",
        use_container_width=True
    )