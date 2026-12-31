
1. Video-1: What is LLM?
2. Video -2: What are tokens? The dictionary of llm is called tokens. This can be different for different model
3. Video-3: What is Embbeding --> The process of converting a token to vector is called embedding
4. Video-4: 
	1. Vector Databases:
		1. Semantic Search
		2. These types of dbs are useful for storing and searching efficiently the vector dbs
5. Video-5:
	1. RAG. (Retrieval Agumented Generation)
		1. ![[Screenshot 2026-12-30 at 3.29.22 PM.png]]
		2. ![[Screenshot 2026-12-30 at 3.31.04 PM.png]]
		3. When you design RAG, you have to handle the following terms properly:
			1. Chunk Size
			2. Embedding model choic
			3. How many chunks to retrieve
6. Video -6: 
	1. How does LLM work ?
		1. It uses transformer to generate the text
		2. Transformer Architecture:
			1. Attention (helps the model to understand which words in the text are more relevant)
			2. Feed Forward Network
			3. Positional Encoding
			4. .. etc
	2. Transformer Design --> Attention --> Processing Language
7. Video -7:
	1. What is Q, K, V in attention?
		1. So the transformer asssigns Q,K,V values for every embedding
		2. The Q - Query. K- Key V - Value
		3. Basically for a text "The cat is drinking."
			1. Chunks - "The", "cate", "is", "drinking"
		4. Q,K - Helps in finding the relavance between two embeddings
		5. Attention Score - Tells how strong is the match
		6. Softmax will convert the value to weights
		7. weights -> This enables how much value to take
		8. Calculating Attention for words in same sentence is called Self Attention
8. Video -8:
	1. Based on above we can understand that the self attention is kind of costly
	2. How are we solving this is by using matrix multiplication
	3. But the matrix multiplication is also does the same operation however we use the hardware whicch was created for the matrix multiplication called GPU's
9. Video-9:
	1. Context Window:
		1. 