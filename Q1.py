from itertools import combinations
from collections import defaultdict, Counter

transactionLog = [
    {'orderId': 1001, 'customerId': 'cust_Ahmed', 'productId': 'prod_10'},
    {'orderId': 1001, 'customerId': 'cust_Ahmed', 'productId': 'prod_12'},
    {'orderId': 1002, 'customerId': 'cust_Bisma', 'productId': 'prod_10'},
    {'orderId': 1002, 'customerId': 'cust_Bisma', 'productId': 'prod_15'},
    {'orderId': 1003, 'customerId': 'cust_Ahmed', 'productId': 'prod_15'},
    {'orderId': 1004, 'customerId': 'cust_Faisal', 'productId': 'prod_12'},
    {'orderId': 1004, 'customerId': 'cust_Faisal', 'productId': 'prod_10'},
]

productCatalog = {
    'prod_10': 'Wireless Mouse',
    'prod_12': 'Keyboard',
    'prod_15': 'USB-C Hub',
}

def processTransactions(transactionsList):
    customerData = defaultdict(set)
    for t in transactionsList:
        customerData[t['customerId']].add(t['productId'])
    return dict(customerData)

def findFrequentPairs(customerData):

    pairCounts = defaultdict(int)
    for customer, products in customerData.items():
        if len(products) < 2:
            continue
        for a, b in combinations(sorted(products), 2):
            pairCounts[(a, b)] += 1
    return dict(pairCounts)

def getRecommendations(targetProductId, frequentPairs):
    recs = []
    for (a, b), cnt in frequentPairs.items():
        if a == targetProductId:
            recs.append((b, cnt))
        elif b == targetProductId:
            recs.append((a, cnt))
    recs.sort(key=lambda x: (-x[1], x[0]))
    return recs

def generateReport(targetProductId, recommendations, catalog):
    print("\nRecommendations Report")
    print(f"Target Product: {targetProductId} - {catalog[targetProductId]}")
    if not recommendations:
        print("No co-purchase data found.")
        return
    print("\nRank | Product ID | Product Name     | Co-Purchase Count")
    
    for i, (pid, cnt) in enumerate(recommendations, start=1):
        print(f"{i:4d} | {pid:10s} | {catalog[pid]:16s} | {cnt:17d}")

customerData = processTransactions(transactionLog)
frequentPairs = findFrequentPairs(customerData)
targetProduct = 'prod_10'
recommendations = getRecommendations(targetProduct, frequentPairs)
generateReport(targetProduct, recommendations, productCatalog)

