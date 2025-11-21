"""
RAG 检索服务
简化版：使用内存存储演示，实际项目可替换为 Qdrant/Milvus/pgvector
"""
from typing import List, Optional
import numpy as np
from sentence_transformers import SentenceTransformer

class SimpleRAGRetriever:
    """
    简化版 RAG 检索器
    使用 sentence-transformers 生成 embedding，内存中检索
    """
    
    def __init__(self):
        # 使用中文预训练模型
        self.encoder = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
        
        # 模拟课程资料（实际应从数据库加载）
        self.mock_documents = [
            {
                "course_id": "c001",
                "chapter_id": "ch003",
                "text": "二叉搜索树（Binary Search Tree，BST）是一种特殊的二叉树。对于树中的任意结点，其左子树上所有结点的关键字均小于该结点的关键字，右子树上所有结点的关键字均大于该结点的关键字。",
                "source": "数据结构教材 第4章"
            },
            {
                "course_id": "c001",
                "chapter_id": "ch003",
                "text": "二叉搜索树的查找操作：从根结点开始，若待查关键字等于当前结点关键字则查找成功；若小于当前结点则在左子树中继续查找；若大于当前结点则在右子树中继续查找。时间复杂度为 O(h)，h 为树高。",
                "source": "数据结构课件 PPT"
            },
            {
                "course_id": "c001",
                "chapter_id": "ch002",
                "text": "线性表的顺序存储结构，即用一段地址连续的存储单元依次存储线性表的数据元素。特点是逻辑相邻的元素在物理位置上也相邻。",
                "source": "数据结构教材 第3章"
            }
        ]
        
        # 预先计算所有文档的 embedding（实际应存储在向量数据库）
        self.document_embeddings = self.encoder.encode(
            [doc["text"] for doc in self.mock_documents],
            convert_to_numpy=True
        )
    
    async def retrieve(
        self,
        query: str,
        course_id: str,
        chapter_id: Optional[str] = None,
        top_k: int = 3
    ) -> List[str]:
        """
        检索与问题相关的课程资料片段
        
        Returns:
            相关文档文本列表
        """
        # 1. 对查询进行 embedding
        query_embedding = self.encoder.encode([query], convert_to_numpy=True)[0]
        
        # 2. 计算余弦相似度
        similarities = np.dot(self.document_embeddings, query_embedding) / (
            np.linalg.norm(self.document_embeddings, axis=1) * np.linalg.norm(query_embedding)
        )
        
        # 3. 过滤：只保留相同课程的文档
        filtered_results = []
        for idx, doc in enumerate(self.mock_documents):
            if doc["course_id"] == course_id:
                # 如果指定了章节，还要匹配章节
                if chapter_id is None or doc["chapter_id"] == chapter_id:
                    filtered_results.append((idx, similarities[idx]))
        
        # 4. 按相似度排序并取 top-k
        filtered_results.sort(key=lambda x: x[1], reverse=True)
        top_indices = [idx for idx, _ in filtered_results[:top_k]]
        
        # 5. 返回文档文本
        retrieved_texts = []
        for idx in top_indices:
            doc = self.mock_documents[idx]
            retrieved_texts.append(f"[来源：{doc['source']}]\n{doc['text']}")
        
        return retrieved_texts

# 单例
rag_retriever = SimpleRAGRetriever()
