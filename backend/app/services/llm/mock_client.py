"""
Mock LLM 客户端
用于演示和测试，无需真实 LLM API
"""
from app.schemas.qa import LLMResponse, KnowledgePoint

def get_mock_response(question: str, course_name: str) -> LLMResponse:
    """
    生成模拟的 LLM 响应
    用于演示系统功能，无需调用真实 API
    """
    
    # 根据问题关键词生成不同的模拟回答
    question_lower = question.lower()
    
    if "二叉" in question or "树" in question:
        return LLMResponse(
            answer=f"""# 关于"{question}"的解答

## 二叉搜索树（Binary Search Tree，BST）

二叉搜索树是一种特殊的二叉树数据结构，具有以下重要特性：

### 定义
对于树中的**任意结点**：
- 左子树上所有结点的关键字 **小于** 该结点的关键字
- 右子树上所有结点的关键字 **大于** 该结点的关键字

### 主要操作

1. **查找操作**
   - 从根结点开始比较
   - 小于当前结点 → 在左子树继续查找
   - 大于当前结点 → 在右子树继续查找
   - 时间复杂度：O(h)，h 为树高

2. **插入操作**
   - 若树为空，新结点作为根结点
   - 否则比较关键字，递归插入到左子树或右子树

3. **删除操作**
   - 叶子结点：直接删除
   - 只有一个子树：用子树替代
   - 有两个子树：用中序后继或前驱替代

### 应用场景
- 动态查找表
- 优先队列实现
- 数据库索引结构（B树/B+树的基础）

> **提示**：请查看教材第4章 树与二叉树 / 4.3 二叉排序树的详细内容。
""",
            knowledge_points=[
                KnowledgePoint(
                    name="二叉搜索树的定义",
                    description="一种特殊的二叉树，左子树所有结点小于根，右子树所有结点大于根",
                    chapter_hint="第4章 树与二叉树 / 4.3 二叉排序树"
                ),
                KnowledgePoint(
                    name="二叉树的遍历",
                    description="前序、中序、后序三种遍历方式，中序遍历 BST 可得到有序序列",
                    chapter_hint="第4章 树与二叉树 / 4.2 二叉树的遍历"
                )
            ],
            suggested_follow_up_questions=[
                "如何判断一个二叉树是否为二叉搜索树？",
                "二叉搜索树和AVL树有什么区别？",
                "为什么二叉搜索树的中序遍历是有序的？"
            ],
            need_image=True,
            image_description="画出一个包含7个结点的二叉搜索树示例，根结点为50，左子树包含30、20、40，右子树包含70、60、80"
        )
    
    elif "线性表" in question or "顺序表" in question or "链表" in question:
        return LLMResponse(
            answer=f"""# 关于"{question}"的解答

## 线性表概述

线性表是最基本、最简单、也是最常用的一种数据结构。

### 定义
线性表（Linear List）是由 n (n≥0) 个**数据特性相同**的元素组成的**有限序列**。

### 两种存储结构

#### 1. 顺序存储（顺序表）
- 用一段**地址连续**的存储单元依次存储线性表的数据元素
- **优点**：
  - 随机访问，时间复杂度 O(1)
  - 存储密度高
- **缺点**：
  - 插入删除需要移动大量元素，O(n)
  - 需要预先分配存储空间

#### 2. 链式存储（链表）
- 用一组**任意**的存储单元存储线性表的元素
- 通过**指针**链接各元素
- **优点**：
  - 插入删除方便，只需修改指针
  - 不需要预先分配空间
- **缺点**：
  - 不支持随机访问
  - 存储密度低（需要额外的指针域）

### 时间复杂度对比

| 操作 | 顺序表 | 链表 |
|------|--------|------|
| 访问 | O(1) | O(n) |
| 插入/删除 | O(n) | O(1)* |

*注：链表的 O(1) 是指已知位置的情况

> **提示**：请参考教材第2章 线性表的详细内容。
""",
            knowledge_points=[
                KnowledgePoint(
                    name="顺序存储结构",
                    description="用连续的存储单元存储数据，支持随机访问但插入删除效率低",
                    chapter_hint="第2章 线性表 / 2.2 顺序表"
                ),
                KnowledgePoint(
                    name="链式存储结构",
                    description="通过指针链接各元素，插入删除灵活但不支持随机访问",
                    chapter_hint="第2章 线性表 / 2.3 链表"
                )
            ],
            suggested_follow_up_questions=[
                "什么情况下应该使用顺序表，什么情况下用链表？",
                "如何实现一个双向链表？",
                "循环链表有什么特点和应用场景？"
            ],
            need_image=True,
            image_description="对比顺序表和单链表的存储结构示意图，展示内存布局和指针关系"
        )
    
    else:
        # 通用回答
        return LLMResponse(
            answer=f"""# 关于"{question}"的解答

感谢你的提问！针对这个问题，让我为你分析：

## 分析思路

根据{course_name}的课程内容，我们可以从以下几个方面来理解：

### 1. 基本概念
首先需要明确该概念的核心定义和适用范围。

### 2. 关键特性
- 了解其主要特点
- 掌握核心原理
- 注意适用条件和边界情况

### 3. 实际应用
在实际问题中如何运用这些知识点。

### 示例代码

\`\`\`python
# 这是一个示例代码框架
def solution():
    # 具体实现需要根据问题调整
    pass
\`\`\`

## 学习建议

1. **理论与实践结合**：先理解概念，再通过编程加深理解
2. **对比学习**：与相关知识点进行对比
3. **多做练习**：通过习题巩固知识

> **提示**：建议查阅教材相关章节，并结合课后习题进行练习。

---

**注意**：这是演示模式的模拟回答。配置真实 LLM API 后，将获得更精准的课程资料引用和详细解答。
""",
            knowledge_points=[
                KnowledgePoint(
                    name="核心概念",
                    description="该问题涉及的主要知识点",
                    chapter_hint="请参考相关章节"
                )
            ],
            suggested_follow_up_questions=[
                "能否举一个具体的例子？",
                "这个知识点在实际中如何应用？"
            ],
            need_image=False,
            image_description=""
        )
