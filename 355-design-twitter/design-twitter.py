
import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        heap = []

        users = self.following[userId] | {userId}

        for uid in users:
            if self.tweets[uid]:
                idx = len(self.tweets[uid]) - 1
                time, tweetId = self.tweets[uid][idx]

                heapq.heappush(
                    heap, (-time, tweetId, uid, idx)
                )

        ans = []

        while heap and len(ans) < 10:
            neg_time, tweetId, uid, idx = heapq.heappop(heap)

            ans.append(tweetId)

            if idx > 0:
                idx -= 1
                time, nextTweet = self.tweets[uid][idx]

                heapq.heappush(
                    heap, (-time, nextTweet, uid, idx)
                )

        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
