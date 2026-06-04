from agents import build_reader_agent, build_search_agent,writer_chain,critic_chain

def run_research_pipeline(topic : str) -> dict:
    state = {}
    #search agent
    print("\n " + "="*50 )
    print("step 1 - search agent working...")

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user",f"Find recent, reliable and detailed information about: {topic}")]
    })
    state['search_result'] = search_result['messages'][-1].content
    print(state['search_result'])

    #reader agent
    print("\n " + "="*50 )
    print("step 2 - reader agent scraping top results...")
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
             "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_result'][:800]}"
        )]
    })

    state['scraped_content'] = reader_result['messages'][-1].content
    print(state['scraped_content'])

    #writer agent
    print("\n " + "="*50 )
    print("step 3 - writer agent writing a report...")

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_result']}\n\n"
        f"SCRAPED CONTENT : \n {state['scraped_content']}\n\n"
    )

    report = writer_chain.invoke({
        "topic": topic, 
        "research": research_combined
    })

    state['report'] = report
    print(state['report'])

    #critic agent
    print("\n " + "="*50 )
    print("step 4 - critic agent evaluating the report...")
    critic_result = critic_chain.invoke({
        "report": state['report']
    })
    state['critic_feedback'] = critic_result
    print(state['critic_feedback'])
    return state

if __name__ == "__main__":
    topic = input("\n Enter a research topic: ")
    run_research_pipeline(topic)



