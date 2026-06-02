from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(topic:str)-> dict:
    state ={}
    # Step 1: Search Agent
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    search_agent = build_search_agent()
    search_results = search_agent.invoke({
        'messages': [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state['search_results'] = search_results['messages'][-1].content

    print('\n Search Results:\n', state['search_results'])

    # Step 2: Reader Agent
    print("\n"+" ="*50)
    print("step 2 - reader agent is scraping top research articles ...")   
    print("="*50)
    reader_agent = build_reader_agent()
    reader_results = reader_agent.invoke({
         "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })
    state['scraped_content'] = reader_results['messages'][-1].content
    print('\n Scraped Content:\n', state['scraped_content'])

    # Step 3: Writer Agent
    print("\n"+" ="*50)
    print("step 3 - writer agent is generating the final report ...")   
    print("="*50)

    research_combined=(
        f"Search Results:\n{state['search_results']}\n\n"
        f"Detailed Scraped Content:\n{state['scraped_content']}"
    )

    state['Report'] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print('\n Final Report:\n', state['Report'])

    # Step 4: Critic Agent
    print("\n"+" ="*50)
    print("step 4 - critic agent is evaluating the report ...")
    print("="*50)

    state['Feedback'] = critic_chain.invoke({
        "report": state['Report']
    })
    print('\n Critic Feedback:\n', state['Feedback'])

    return state

if __name__ == "__main__":
    topic = input("Enter a research topic: ")
    run_research_pipeline(topic)