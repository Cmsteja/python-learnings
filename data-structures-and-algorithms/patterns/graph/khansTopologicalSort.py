from collections import defaultdict, deque


def khansTopSort(numCourses, prerequisites):
    adj = defaultdict()
    in_degree = [0] * numCourses
    for course, prereq in prerequisites:
        adj[prereq].append(course)
        in_degree[course] += 1
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    completed_courses = 0

    while queue:
        curr = queue.popleft()
        completed_courses += 1

        # Reduce in-degree for dependent courses
        for next_course in adj[curr]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

        # If we processed all courses, no cycle exists
    return completed_courses == numCourses


if __name__ =="__main__":
    khansTopSort()