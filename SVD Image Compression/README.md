
# **📘 SVD Image Compression – README**

## **📖 Introduction**

This project demonstrates **image compression** using **Singular Value Decomposition (SVD)**, a fundamental tool in linear algebra.
The notebook provides a fully modular implementation, along with both **grayscale** and **color** examples.

---

# **🧮 Mathematical Background**

## **🔹 Singular Value Decomposition (SVD)**

For any real matrix ($ A \in \mathbb{R}^{m \times n} $),

$$A = U \Sigma V^{T}
$$
where:

- ( $U \in \mathbb{R}^{m \times m}$ ) is orthogonal
- ( $V \in \mathbb{R}^{n \times n}$ ) is orthogonal
- ( $\Sigma \in \mathbb{R}^{m \times n} $) is diagonal with **singular values** ($ \sigma_1 \geq \sigma_2 \geq \dots $)

### **Rank-r Approximation**

The best low-rank approximation (Eckart–Young Theorem) is:

$$A_r = U_r \Sigma_r V_r^{T}
$$
where ( $r < \min(m,n)$ ).

---

## **💡 Why SVD Works for Compression**

- Most image energy is concentrated in the first few singular values.
- Using only the top-( r ) values reduces storage while retaining most image structure.

---

# **⚙️ Features**

## **1. Modular Utility Functions**

✔ SVD computation<br>
✔ Rank-( r ) reconstruction<br>
✔ Frobenius norm error<br>
✔ Storage estimation<br>
✔ Energy capture analysis

---

## **2. Rank Selection Methods**

### **🔋 Energy-Based Rank**

Select the smallest ( r ) such that:

$$
\frac{\sum_{i=1}^{r} \sigma_i}{\sum_{i=1}^{k} \sigma_i} \times 100 \geq E_{\text{target}}
$$

---

### **💾 Storage-Based Rank**

Original storage:

$$
m \times n
$$

Compressed storage:

$$
r(m + n + 1)
$$

Storage percentage:

$$
\text{Storage}(r) = \frac{r(m+n+1)}{mn} \times 100
$$

---

### **📉 Error-Based (Norm) Rank**

Choose the smallest ( r ) such that:

$$| A - A_r |_F \leq \epsilon_{\text{max}}$$

---

# **🖼️ Examples Included**

## **📘 Grayscale Example**

- Load grayscale image
- Perform SVD
- Visualize reconstruction for different ( r )
- Compare storage and error metrics

## **🌈 Color (RGB) Example**

- Apply SVD independently on **R, G, B** channels
- Reconstruct using same or different ranks per channel
- Display side-by-side comparison

---

# **🚀 How to Use**

1. Open the notebook
2. Run all utility cells
3. Load any image
4. Select compression criterion:

   - `"energy"`
   - `"storage"`
   - `"norm"`

5. View compressed outputs and metrics
