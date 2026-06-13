from __future__ import annotations

from copy import deepcopy
from typing import Any

CognitiveLevels = ["Recognition", "Understanding", "Application", "Debugging"]

CURRICULUM: dict[str, dict[str, Any]] = {
    "Programming Fundamentals": {
        "summary": "Build the foundation for reasoning about data structures, control flow, and debugging habits.",
        "difficulty": "Beginner → Intermediate",
        "prerequisites": ["Basic syntax", "Variables", "Conditional logic"],
        "learning_objectives": [
            "Recognize what each core data structure does.",
            "Explain how operations change behavior and state.",
            "Apply the structure in simple scenarios.",
            "Debug common mistakes by tracing state changes.",
        ],
        "topics": [
            {
                "id": "arrays",
                "name": "Arrays",
                "difficulty": "Beginner",
                "summary": "Indexed collections that store values in contiguous order.",
                "examples": ["scores = [10, 20, 30]", "names[0] returns the first item"],
                "levels": {
                    "Recognition": [
                        {
                            "concept": "Array definition",
                            "focus": "Recognize the purpose of an array.",
                            "key_points": ["ordered collection", "index-based access", "usually same-type values"],
                            "misconceptions": ["arrays are unordered", "arrays have no indexes"],
                            "examples": ["scores = [10, 20, 30]"],
                        },
                        {
                            "concept": "Indexing basics",
                            "focus": "Recognize how positions map to elements.",
                            "key_points": ["first position is often index 0", "indexes pick specific items"],
                            "misconceptions": ["index 1 is always the first item"],
                            "examples": ["names[0] returns the first name"],
                        },
                    ],
                    "Understanding": [
                        {
                            "concept": "Traversal",
                            "focus": "Explain how to visit each element in order.",
                            "key_points": ["loop through values", "read items sequentially"],
                            "misconceptions": ["traversal automatically changes the array"],
                            "examples": ["for value in arr: ..."],
                        },
                        {
                            "concept": "Update and access",
                            "focus": "Explain reading and writing by index.",
                            "key_points": ["read via index", "write via index"],
                            "misconceptions": ["updating one element changes all elements"],
                            "examples": ["arr[2] = 99"],
                        },
                    ],
                    "Application": [
                        {
                            "concept": "Insert and remove patterns",
                            "focus": "Apply array operations in a routine task.",
                            "key_points": ["shift elements", "maintain order", "handle size changes"],
                            "misconceptions": ["insertion is always O(1)"],
                            "examples": ["insert a new score at position 2"],
                        },
                        {
                            "concept": "Array-based problem solving",
                            "focus": "Use arrays to solve a small problem.",
                            "key_points": ["scan once", "store results", "track values"],
                            "misconceptions": ["a problem must use recursion"],
                            "examples": ["find the maximum value"],
                        },
                    ],
                    "Debugging": [
                        {
                            "concept": "Bounds errors",
                            "focus": "Diagnose index range mistakes.",
                            "key_points": ["check array length", "avoid invalid indices"],
                            "misconceptions": ["length equals the last valid index"],
                            "examples": ["arr[len(arr)] is out of range"],
                        },
                        {
                            "concept": "Off-by-one mistakes",
                            "focus": "Find logic errors caused by loop boundaries.",
                            "key_points": ["watch start/end conditions", "test edge cases"],
                            "misconceptions": ["loop limits do not affect correctness"],
                            "examples": ["for i in range(len(arr) - 1): ..."],
                        },
                    ],
                },
            },
            {
                "id": "stack",
                "name": "Stack",
                "difficulty": "Beginner",
                "summary": "Last-In, First-Out structure used for nested operations.",
                "examples": ["Browser back button", "Undo in editors"],
                "levels": {
                    "Recognition": [
                        {
                            "concept": "Stack definition",
                            "focus": "Recognize stack behavior.",
                            "key_points": ["LIFO", "push and pop", "top element"],
                            "misconceptions": ["stacks behave like queues"],
                            "examples": ["browser back button"],
                        },
                        {
                            "concept": "Basic operations",
                            "focus": "Recognize push, pop, and peek.",
                            "key_points": ["push adds", "pop removes", "peek inspects"],
                            "misconceptions": ["pop only reads without removing"],
                            "examples": ["push(5) then pop()"],
                        },
                    ],
                    "Understanding": [
                        {
                            "concept": "Operation effects",
                            "focus": "Explain what each stack operation changes.",
                            "key_points": ["top changes", "size changes", "last value removed first"],
                            "misconceptions": ["bottom item is removed first"],
                            "examples": ["push A, push B, pop => B"],
                        },
                        {
                            "concept": "Common uses",
                            "focus": "Explain where stacks are useful.",
                            "key_points": ["function calls", "undo", "expression handling"],
                            "misconceptions": ["stacks only appear in textbooks"],
                            "examples": ["undo in editors"],
                        },
                    ],
                    "Application": [
                        {
                            "concept": "Simulate a stack",
                            "focus": "Apply stack behavior to a sequence of actions.",
                            "key_points": ["track order", "apply LIFO", "update top"],
                            "misconceptions": ["push and pop can be applied in any order"],
                            "examples": ["push 1, push 2, pop => 2"],
                        },
                        {
                            "concept": "Matching parentheses",
                            "focus": "Use a stack to reason about balancing.",
                            "key_points": ["open and close symbols", "track nesting", "validate order"],
                            "misconceptions": ["only the number of brackets matters"],
                            "examples": ["(a + b) * (c + d)"],
                        },
                    ],
                    "Debugging": [
                        {
                            "concept": "Underflow detection",
                            "focus": "Diagnose popping from an empty stack.",
                            "key_points": ["check empty state", "guard before pop"],
                            "misconceptions": ["pop always succeeds"],
                            "examples": ["avoid pop when stack is empty"],
                        },
                        {
                            "concept": "Wrong-top errors",
                            "focus": "Detect mistakes in top access or update logic.",
                            "key_points": ["peek before remove", "respect top pointer"],
                            "misconceptions": ["top can be read after removal with no issue"],
                            "examples": ["use peek before pop when debugging order"],
                        },
                    ],
                },
            },
            {
                "id": "queue",
                "name": "Queue",
                "difficulty": "Intermediate",
                "summary": "First-In, First-Out structure for orderly processing.",
                "examples": ["ticket line", "print jobs"],
                "levels": {
                    "Recognition": [
                        {
                            "concept": "Queue definition",
                            "focus": "Recognize FIFO behavior.",
                            "key_points": ["first in, first out", "front and rear"],
                            "misconceptions": ["queues remove the newest item first"],
                            "examples": ["ticket line"],
                        },
                        {
                            "concept": "Queue operations",
                            "focus": "Recognize enqueue and dequeue.",
                            "key_points": ["enqueue adds", "dequeue removes", "front is next"],
                            "misconceptions": ["enqueue removes items"],
                            "examples": ["enqueue A, enqueue B, dequeue => A"],
                        },
                    ],
                    "Understanding": [
                        {
                            "concept": "Processing order",
                            "focus": "Explain why FIFO matters.",
                            "key_points": ["fair ordering", "stable processing", "front-first logic"],
                            "misconceptions": ["order does not affect output"],
                            "examples": ["print jobs are handled in arrival order"],
                        },
                        {
                            "concept": "Real-world use cases",
                            "focus": "Explain where queues appear in systems.",
                            "key_points": ["scheduling", "buffers", "task pipelines"],
                            "misconceptions": ["queues are only academic"],
                            "examples": ["CPU task queue"],
                        },
                    ],
                    "Application": [
                        {
                            "concept": "Simulate a queue",
                            "focus": "Apply FIFO behavior to a sequence of actions.",
                            "key_points": ["track front", "remove oldest", "add new items at rear"],
                            "misconceptions": ["newest item should leave first"],
                            "examples": ["enqueue 1, enqueue 2, dequeue => 1"],
                        },
                        {
                            "concept": "Buffering tasks",
                            "focus": "Use a queue to reason about work buffering.",
                            "key_points": ["store pending work", "process in order", "avoid starvation"],
                            "misconceptions": ["buffering means random access"],
                            "examples": ["video streaming buffer"],
                        },
                    ],
                    "Debugging": [
                        {
                            "concept": "Empty queue errors",
                            "focus": "Identify mistakes caused by removing from an empty queue.",
                            "key_points": ["check emptiness", "guard dequeue"],
                            "misconceptions": ["dequeue always succeeds"],
                            "examples": ["return safely when queue is empty"],
                        },
                        {
                            "concept": "Front/rear confusion",
                            "focus": "Trace errors in front and rear pointer updates.",
                            "key_points": ["front stays oldest", "rear receives new items"],
                            "misconceptions": ["front and rear are interchangeable"],
                            "examples": ["update rear on enqueue"],
                        },
                    ],
                },
            },
            {
                "id": "linked-list",
                "name": "Linked List",
                "difficulty": "Intermediate",
                "summary": "Nodes connected by references, enabling flexible insertion and removal.",
                "examples": ["node -> node -> node", "next pointers"],
                "levels": {
                    "Recognition": [
                        {
                            "concept": "Linked list definition",
                            "focus": "Recognize the node-and-link structure.",
                            "key_points": ["nodes", "references", "next pointer"],
                            "misconceptions": ["nodes are stored contiguously"],
                            "examples": ["node -> node -> node"],
                        },
                        {
                            "concept": "Head and tail",
                            "focus": "Recognize the entry and end points.",
                            "key_points": ["head starts the list", "tail ends the list"],
                            "misconceptions": ["any node can always be reached instantly"],
                            "examples": ["head points to the first node"],
                        },
                    ],
                    "Understanding": [
                        {
                            "concept": "Traversal in linked lists",
                            "focus": "Explain how nodes are visited one by one.",
                            "key_points": ["follow next pointers", "stop at null"],
                            "misconceptions": ["you can jump to an index directly"],
                            "examples": ["walk from head to tail"],
                        },
                        {
                            "concept": "Insertion behavior",
                            "focus": "Explain why insertion can be efficient.",
                            "key_points": ["reconnect pointers", "no shifting of elements"],
                            "misconceptions": ["insertion always requires moving all nodes"],
                            "examples": ["insert after a known node"],
                        },
                    ],
                    "Application": [
                        {
                            "concept": "Insert and delete nodes",
                            "focus": "Apply pointer changes to mutate a list.",
                            "key_points": ["update next references", "preserve chain integrity"],
                            "misconceptions": ["changing one link never affects the rest"],
                            "examples": ["remove the second node"],
                        },
                        {
                            "concept": "Use cases for linked lists",
                            "focus": "Use linked lists in a realistic scenario.",
                            "key_points": ["dynamic growth", "easy insertion", "reference-based structure"],
                            "misconceptions": ["linked lists are always faster than arrays"],
                            "examples": ["playlist nodes"],
                        },
                    ],
                    "Debugging": [
                        {
                            "concept": "Broken link errors",
                            "focus": "Detect mistakes that disconnect the list.",
                            "key_points": ["preserve next references", "avoid losing nodes"],
                            "misconceptions": ["a node can be removed without rewiring pointers"],
                            "examples": ["store next before rewiring"],
                        },
                        {
                            "concept": "Null pointer mistakes",
                            "focus": "Diagnose unsafe access to empty links.",
                            "key_points": ["check for null", "guard traversal steps"],
                            "misconceptions": ["next always exists"],
                            "examples": ["if node is None: stop"],
                        },
                    ],
                },
            },
        ],
    }
}

TOPIC_SEQUENCE = [topic["id"] for topic in CURRICULUM["Programming Fundamentals"]["topics"]]


def get_program() -> dict[str, Any]:
    return deepcopy(CURRICULUM["Programming Fundamentals"])


def get_topics() -> list[dict[str, Any]]:
    return deepcopy(CURRICULUM["Programming Fundamentals"]["topics"])


def get_topic(topic_id: str) -> dict[str, Any]:
    for topic in CURRICULUM["Programming Fundamentals"]["topics"]:
        if topic["id"] == topic_id:
            return deepcopy(topic)
    raise KeyError(topic_id)


def topic_index(topic_id: str) -> int:
    return TOPIC_SEQUENCE.index(topic_id)


def level_index(level: str) -> int:
    return CognitiveLevels.index(level)


def get_concept(topic_id: str, cognitive_level: str, concept_index: int) -> dict[str, Any]:
    topic = get_topic(topic_id)
    concepts = topic["levels"][cognitive_level]
    return deepcopy(concepts[concept_index % len(concepts)])


def next_topic(topic_id: str) -> str | None:
    idx = topic_index(topic_id)
    if idx + 1 < len(TOPIC_SEQUENCE):
        return TOPIC_SEQUENCE[idx + 1]
    return None


def default_topic() -> str:
    return TOPIC_SEQUENCE[0]


def topic_overview(topic_id: str) -> dict[str, Any]:
    topic = get_topic(topic_id)
    return {
        "id": topic["id"],
        "name": topic["name"],
        "difficulty": topic["difficulty"],
        "summary": topic["summary"],
        "examples": topic.get("examples", []),
        "learning_objectives": get_program()["learning_objectives"],
        "prerequisites": get_program()["prerequisites"],
        "levels": list(topic["levels"].keys()),
    }
