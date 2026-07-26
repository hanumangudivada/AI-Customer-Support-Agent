from graph import graph


def main():
    ticket = input("Enter your support ticket: ")

    initial_state = {
        "ticket": ticket,
        "responses": {}
    }

    config = {
        "configurable": {
            "thread_id": "support-001"
        }
    }

    graph.invoke(initial_state, config=config)

    snapshot = graph.get_state(config)

    # Check if execution is interrupted
    if snapshot.next:
        print("\n========== HUMAN REVIEW REQUIRED ==========\n")

        print(f"Overall Confidence : {snapshot.values['overall_confidence']}")
        print(f"Final Response     : {snapshot.values['final_response']}")

        reviewed_response = input("\nEnter reviewed response: ")

        graph.update_state(
            config,
            {
                "review_feedback": reviewed_response
            }
        )

        graph.invoke(None, config=config)

        snapshot = graph.get_state(config)

    result = snapshot.values

    print("\n========== Ticket Analysis ==========\n")
    print(f"Categories : {result['categories']}")
    print(f"Urgency    : {result['urgency']}")
    print(f"Summary    : {result['summary']}")
    print(f"Sentiment  : {result['sentiment']}")

    print("\n========== Specialist Responses ==========\n")

    for agent, response in result["responses"].items():
        print(f"{agent.upper()} AGENT")
        print(f"Response   : {response['response']}")
        print(f"Confidence : {response['confidence']}")
        print("-" * 50)

    print("\n========== Final Response ==========\n")
    print(result["final_response"])

    print(f"\nResolution Status : {result['resolution_status']}")
    



if __name__ == "__main__":
    main()