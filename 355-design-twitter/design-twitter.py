import heapq
from collections import defaultdict


class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets: dict[int, list[list[int]]] = defaultdict(list)
       
        self.following: dict[int, set[int]] = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append([self.time, tweetId])

    def getNewsFeed(self, userId: int) -> list[int]:
        
        sources = set(self.following[userId])
        sources.add(userId)

        
        heap: list[tuple[int, int, int, int]] = []

        for uid in sources:
            user_tweets = self.tweets.get(uid)
            if user_tweets:
                idx = len(user_tweets) - 1
                ts, tid = user_tweets[idx]
                heapq.heappush(heap, (-ts, tid, uid, idx))

        feed: list[int] = []
        while heap and len(feed) < 10:
            _, tid, uid, idx = heapq.heappop(heap)
            feed.append(tid)
            if idx > 0:
                prev_idx = idx - 1
                ts, prev_tid = self.tweets[uid][prev_idx]
                heapq.heappush(heap, (-ts, prev_tid, uid, prev_idx))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].discard(followeeId)