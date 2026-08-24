"""熵与相关函数：$h(x)$、$H(X)$、$H(X,Y)$、$D_{\\mathrm{KL}}(P\\|Q)$。

命名贴合原书术语（`shannon_information_content` / `entropy` / `relative_entropy` /
`redundancy`），便于回查原文。零运行时依赖：这里要算的全是求和与 $\\log$，
引向量化库只会把要看清的东西藏起来。
"""
