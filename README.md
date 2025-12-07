# Energy-Efficient TinyML for Wireless Sensor Networks

This thesis project implements TinyML (Tiny Machine Learning) in wireless sensor networks with dynamic model adaptation and cluster-based architecture.

## 🔬 Research Overview

This research addresses the deployment of machine learning models on resource-constrained sensor nodes while maintaining prediction accuracy and minimizing energy consumption through intelligent cluster-based inference and adaptive retraining.

## 📊 Key Results

- **Mismatch Rate**: 32.96% with static model
- **Energy Consumption**:
  - Static: 2.127 mJ per epoch
  - Dynamic (with retraining): 775.627 mJ per epoch (365x increase)
- **Latency**:
  - Static: 0.17s per cycle
  - Dynamic: 1.72s per cycle (10x increase)
- **Retraining Frequency**: 77.35% of prediction cycles

## 📁 Project Structure

### Core Notebooks
1. **`1. data_cleaning_and-preparing.ipynb`** - Intel Berkeley dataset preprocessing with advanced temporal features and 40/60 train/test split
2. **`2. Cluster_head,_selection.ipynb`** - K-means clustering and multi-criteria cluster head selection
3. **`2.1_clustering_comparison.ipynb`** - Comprehensive clustering algorithm comparison (K-Means, DBSCAN, Hierarchical, etc.)
4. **`3. model_training_and_prediction (2).ipynb`** - TinyML model training (Decision Tree) and prediction
5. **`3.1_model_comparison.ipynb`** - Comprehensive ML model comparison with energy impact analysis
6. **`4. energy_consumption.py`** - Energy consumption analysis and modeling
7. **`5. Latency_and_delay_model.ipynb`** - M/M/1 queueing theory for latency analysis
8. **`6. retraining_simulation (1).ipynb`** - Dynamic retraining simulation with SGD

### Support Files
- **`1.1. clustering_represenntation.py`** - Visualization of sensor node clustering
- **`mote_locs.txt`** - Sensor node coordinates (54 nodes)
- **`connectivity.txt`** - Network connectivity matrix
- **`data.txt`** - Raw Intel Berkeley dataset (~150MB)
- **`model_data.txt`** - Training dataset (40%)
- **`realtime_data.txt`** - Test dataset (60%)
- **`p_mis.txt`** - Measured prediction mismatch rate
- **`best_clustering_algorithm.txt`** - Selected best clustering algorithm (K-Means)
- **`best_clustering_labels.txt`** - Cluster assignments for all nodes
- **`clustering_comparison_results.csv`** - Clustering algorithm comparison metrics
- **`clustering_comparison.png`** - Visualization of clustering results

## 🛠 Technical Stack

- **Languages**: Python
- **ML Libraries**: scikit-learn, pandas, numpy
- **Clustering**: K-means with spatial coordinates
- **Model**: Decision Tree Regressor (embedded-friendly)
- **Dataset**: Intel Berkeley Research Lab sensor data (54 motes, 1.15M records)

## 🎯 Key Contributions

1. **Hybrid Edge-Cloud Architecture**: TinyML inference at cluster heads with cloud-based retraining
2. **Dynamic Energy/Latency Trade-offs**: Quantified the cost of model adaptation
3. **Real-world Validation**: Using actual sensor network data
4. **Multi-objective Optimization**: Balanced energy, latency, and accuracy

## 🚀 Getting Started

1. Clone this repository
2. Install dependencies: `pip install pandas numpy scikit-learn matplotlib jupyter`
3. Run notebooks in sequential order (1 → 6)
4. The Intel Berkeley dataset is included as `data.txt`

## 📈 Research Focus Areas

- **TinyML/Edge AI**: Machine learning on microcontrollers
- **Wireless Sensor Networks**: Energy-efficient distributed computing
- **Dynamic Model Adaptation**: Online learning and retraining
- **Energy Optimization**: Hardware-aware ML deployment

## 📄 Citation

If you use this work, please cite:
```
[Your thesis citation will go here]
```

## 📞 Contact

[Your contact information]

---

**Keywords**: TinyML, Wireless Sensor Networks, Edge AI, Energy Efficiency, Dynamic Retraining, Cluster-based Architecture