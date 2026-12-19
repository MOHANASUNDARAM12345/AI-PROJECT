
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

from sklearn.cluster import KMeans, AgglomerativeClustering

from sklearn.metrics import (
    accuracy_score,
    silhouette_score,
    adjusted_rand_score
)

# ==========================================
# 1. CREATE FRUIT DATASET
# ==========================================

np.random.seed(42)

# Apple data
apple_weight = np.random.normal(150, 10, 500)
apple_size = np.random.normal(7.0, 0.4, 500)

# Banana data
banana_weight = np.random.normal(115, 8, 500)
banana_size = np.random.normal(4.0, 0.3, 500)

apple_data = np.column_stack((apple_weight, apple_size))
banana_data = np.column_stack((banana_weight, banana_size))

X = np.vstack((apple_data, banana_data))

y = np.array(
    ["Apple"] * 500 + ["Banana"] * 500
)

# ==========================================
# 2. TRAIN AND TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ==========================================
# 3. SUPERVISED LEARNING
# ==========================================

models = {

    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),

    "SVM": make_pipeline(
        StandardScaler(),
        SVC(kernel="rbf")
    ),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=5,
        random_state=42
    )
}

print("\n==========================================")
print("       FRUIT MACHINE LEARNING PROJECT")
print("==========================================")

print("\nSUPERVISED LEARNING")
print("------------------------------------------")

results = {}

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(
        y_test,
        predictions
    ) * 100

    results[name] = accuracy

    print(f"{name} Accuracy: {accuracy:.2f}%")

best_model = max(results, key=results.get)

print("\nBest Supervised Model:", best_model)
print(f"Best Accuracy: {results[best_model]:.2f}%")

# ==========================================
# 4. UNSUPERVISED LEARNING
# ==========================================

print("\nUNSUPERVISED LEARNING")
print("------------------------------------------")

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# K-Means
kmeans = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

kmeans_labels = kmeans.fit_predict(X_scaled)

kmeans_silhouette = silhouette_score(
    X_scaled,
    kmeans_labels
) * 100

kmeans_ari = adjusted_rand_score(
    y,
    kmeans_labels
) * 100

print("\nK-Means Clustering")
print("Number of Clusters: 2")
print(f"Silhouette Score: {kmeans_silhouette:.2f}%")
print(f"Adjusted Rand Score: {kmeans_ari:.2f}%")

# Hierarchical Clustering
hierarchical = AgglomerativeClustering(
    n_clusters=2
)

hierarchical_labels = hierarchical.fit_predict(X_scaled)

hierarchical_silhouette = silhouette_score(
    X_scaled,
    hierarchical_labels
) * 100

hierarchical_ari = adjusted_rand_score(
    y,
    hierarchical_labels
) * 100

print("\nHierarchical Clustering")
print("Number of Clusters: 2")
print(f"Silhouette Score: {hierarchical_silhouette:.2f}%")
print(f"Adjusted Rand Score: {hierarchical_ari:.2f}%")

# ==========================================
# 5. FINAL SUMMARY
# ==========================================

print("\n==========================================")
print("              FINAL SUMMARY")
print("==========================================")

print("\nSUPERVISED RESULTS")

for name, accuracy in results.items():
    print(f"{name}: {accuracy:.2f}%")

print("\nUNSUPERVISED RESULTS")

print(f"K-Means Silhouette: {kmeans_silhouette:.2f}%")
print(f"K-Means ARI: {kmeans_ari:.2f}%")

print(f"Hierarchical Silhouette: {hierarchical_silhouette:.2f}%")
print(f"Hierarchical ARI: {hierarchical_ari:.2f}%")

print("\nBest Supervised Model:", best_model)
print(f"Best Accuracy: {results[best_model]:.2f}%")

print("\n==========================================")
print("       PROJECT COMPLETED SUCCESSFULLY")
print("==========================================")
