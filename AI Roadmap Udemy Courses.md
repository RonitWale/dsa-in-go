# Udemy and YouTube Resources for the AI Engineer Roadmap

Dec 2, 2026 · companion to "AI Engineer Roadmap Nov 2026 to Nov 2027.md"

Udemy is strong for some steps of the roadmap and weak for others. Where it's weak, the better non-Udemy resource is named instead. Every step also has a free YouTube alternative.

Only the courses marked ✅ were checked online (Dec 2026). Everything else, including all the YouTube picks, is a well-known resource named from memory. Check that it's still current before you commit time or money.

## Phase 1: Python and math foundations

| Step | Best pick | YouTube alternative | Note |
| --- | --- | --- | --- |
| Python | **Skip Udemy** | Corey Schafer's Python tutorials | You already code. Pick only the topics you need: classes, decorators, generators, context managers. |
| Linear algebra | *Complete linear algebra: theory and implementation in code*, Mike X Cohen | 3Blue1Brown, *Essence of Linear Algebra* | Watch 3Blue1Brown first for intuition, whichever you pick. |
| Calculus | **3Blue1Brown (free)** | 3Blue1Brown, *Essence of Calculus* | Better than any Udemy calculus course for building intuition. |
| Probability and statistics | *Master statistics & machine learning: intuition, math, code*, Mike X Cohen | StatQuest (Josh Starmer) | Do only the sections the roadmap lists. |
| FastAPI | *FastAPI – The Complete Course*, Eric Roby | freeCodeCamp, *Python API Development* (Sanjeev Thiyagarajan, about 19 hours) | |
| Docker | *Docker Mastery*, Bret Fisher | TechWorld with Nana, *Docker Tutorial for Beginners* | Optional. You may already know enough from AWS ECR. |

## Phase 2: ML and deep learning

| Step | Best pick | YouTube alternative | Note |
| --- | --- | --- | --- |
| Core ML ideas | Andrew Ng's ML Specialization (concept videos only, per the roadmap) | StatQuest's machine learning playlist | |
| Neural nets from zero | *A deep understanding of deep learning*, Mike X Cohen | Andrej Karpathy, *Neural Networks: Zero to Hero* | Karpathy is the roadmap's main resource here. The Udemy course is a supplement. |
| PyTorch | Same Mike X Cohen course | freeCodeCamp, *Learn PyTorch for Deep Learning* (Daniel Bourke, about 25 hours) | |

## Phase 3: Transformers from the inside

| Step | Best pick | YouTube alternative | Note |
| --- | --- | --- | --- |
| Transformers and LLM internals | ✅ [*Deep Understanding of LLMs*](https://udemy.com/course/dullms_x), Mike X Cohen | Karpathy's *Let's build GPT*, *Let's build the GPT tokenizer* and *Let's reproduce GPT-2*, plus 3Blue1Brown's transformer and attention videos | The Udemy course is about 91 hours, so use it as a reference. Karpathy and Raschka stay your main resources. |
| Training and scaling | Raschka's book (per the roadmap) | Stanford CS336, *Language Modeling from Scratch* (lectures on YouTube) | Pick lectures, don't watch the whole course. |
| Model APIs and tool calling | ✅ *AI Engineer Core Track*, Ed Donner (first weeks) | **Official Anthropic and OpenAI docs** | The docs are better than any video for this. |

## Phase 4: Fine-tuning, inference and RAG

| Step | Best pick | YouTube alternative | Note |
| --- | --- | --- | --- |
| RAG and QLoRA fine-tuning | ✅ *AI Engineer Core Track: LLM Engineering, RAG, QLoRA, Agents*, Ed Donner | Fine-tuning: Umar Jamil (LoRA and QLoRA explained) and Trelis Research. RAG: freeCodeCamp, *RAG from Scratch* (Lance Martin) | If you buy only one course in the whole plan, make it the Ed Donner one. |
| Inference and vLLM | **DeepLearning.AI's free vLLM course** | Umar Jamil's KV cache and quantization videos | No Udemy course does this well. |
| Vector database (Qdrant) | **Qdrant's own docs and tutorials** | Qdrant's YouTube channel, and James Briggs on HNSW and vector search | No good Udemy option. |
| Redis | *Redis: The Complete Developer's Guide*, Stephen Grider | Redis's official YouTube channel | Do the core sections only. |
| Evals | **Hamel Husain's free writing** | Parlance Labs channel (recorded LLM evals talks by Hamel Husain and others) | Udemy has nothing worth paying for here. |
| A/B testing | **Udacity's free "A/B Testing" course (by Google)** | Emma Ding's A/B testing interview videos | |

## Phase 5: Agents and production

| Step | Best pick | YouTube alternative | Note |
| --- | --- | --- | --- |
| Agents and MCP | ✅ *AI Engineer Agentic Track: The Complete Agent & MCP Course*, Ed Donner | Anthropic's channel (agent and MCP talks) and the LangChain channel (LangGraph tutorials) | The Udemy course: 4.7 stars from about 22.7k ratings, around 17 hours, updated Nov 2025 (figures from a third-party listing). Covers the OpenAI Agents SDK, CrewAI, LangGraph and MCP. |
| LangGraph in depth | *LangGraph – Develop LLM powered AI agents*, Eden Marco | LangChain Academy's free LangGraph course | Only if Ed Donner's coverage isn't enough. |
| Langfuse and MLflow | **Their official docs** | Langfuse's and MLflow's own YouTube channels | No clear winner on Udemy. |

## Phase 6: Interview prep

| Step | Best pick | YouTube alternative |
| --- | --- | --- |
| DSA | Keep using TUF+. Don't add another resource. | take U forward (Striver), which matches TUF+ |
| System design | *Mastering the System Design Interview*, Frank Kane | ByteByteGo, and Hello Interview (which also covers ML system design) |

## Phase 7: Data engineering

| Step | Best pick | YouTube alternative | Note |
| --- | --- | --- | --- |
| Advanced SQL | **DataLemur (free)** | Ankit Bansal (SQL interview problems) | You know Postgres already. A Udemy SQL course would be too basic. |
| Airflow | *The Complete Hands-On Introduction to Apache Airflow*, Marc Lamberti | Marc Lamberti's YouTube channel | Lamberti is an Airflow specialist. |
| dbt | *The Complete dbt Bootcamp: Zero to Hero*, Zoltan C. Toth | Kahan Data Solutions | |
| Spark | *Taming Big Data with Apache Spark and Python*, Frank Kane | Darshil Parmar | |
| Kafka | *Learn Apache Kafka for Beginners*, Stéphane Maarek | Confluent Developer, *Kafka 101* | |
| All of Phase 7 | **DataTalksClub Data Engineering Zoomcamp (free)** | DataTalksClub's channel (the Zoomcamp lectures) | Could replace the four courses above. |

## What to actually buy

The roadmap's rule is "one resource at a time", so choose either the Udemy course or the YouTube alternative for each step, not both. Udemy sales happen almost every week, so buy each course when you reach its phase:

1. **Now:** Mike X Cohen's *Linear algebra* (Phase 1)
2. **Feb 2027:** Mike X Cohen's *Deep understanding of deep learning*
3. **Jun 2027:** Ed Donner's *Core Track*
4. **Aug 2027:** Ed Donner's *Agentic Track*
5. **Sep 2027:** Marc Lamberti's *Airflow*, or the free Zoomcamp instead

To spend nothing, the YouTube column alone covers the whole roadmap. You give up the structured exercises the paid courses include.

## Sources

- [AI Engineer Agentic Track listing (ctgoodjobs mirror)](https://www2.ctgoodjobs.hk/Learning/1445557738/udemy/ai-engineer-agentic-track-the-complete-agent-mcp-course)
- [Ed Donner Core Track mention (LinkedIn)](https://gr.linkedin.com/in/mina-stathi-268289160)
- [Udemy: Deep Understanding of LLMs (Mike X Cohen)](https://udemy.com/course/dullms_x)
- [OpenCourser: A deep understanding of AI LLM mechanisms](https://opencourser.com/course/4e6nsj/a-deep-understanding-of-ai-large-language-model-mechanisms)
- [vLLM blog: DeepLearning.AI vLLM course](https://vllm.ai/blog/2026-06-03-deeplearning-ai-vllm-course)
- [Udemy: Open-Source LLMs: Llama & Mistral Deep Dive](https://www.udemy.com/course/open-source-llms-llama-mistral-deep-dive/)
- [Udemy: Fine-Tuning LLMs: LoRA, RLHF & Deployment Deep Dive](https://www.udemy.com/course/fine-tuning-llms-lora-rlhf-deployment-deep-dive/)
