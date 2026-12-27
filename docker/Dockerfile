FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

# 1. 基本ツール・ビルド依存・Frama-C・C-Reduceの導入
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    ninja-build \
    git \
    curl \
    ca-certificates \
    gnupg \
    pkg-config \
    zlib1g-dev \
    libzstd-dev \
    libedit-dev \
    libxml2-dev \
    libcurl4-openssl-dev \
    frama-c-base \
    creduce \
    python3 \
    python3-venv \
    python3-pip \
    parallel \
    time \
    && rm -rf /var/lib/apt/lists/*

# 2. LLVM 22 公式リポジトリの追加と導入（llvm-cbeとバージョンを統一）
RUN curl -fsSL https://apt.llvm.org/llvm-snapshot.gpg.key \
    | gpg --dearmor -o /usr/share/keyrings/llvm-archive-keyring.gpg && \
    echo "deb [signed-by=/usr/share/keyrings/llvm-archive-keyring.gpg] http://apt.llvm.org/noble/ llvm-toolchain-noble-22 main" \
    > /etc/apt/sources.list.d/llvm-22.list && \
    apt-get update && apt-get install -y --no-install-recommends \
    llvm-22 \
    llvm-22-dev \
    llvm-22-tools \
    clang-22 \
    clang-tidy-22 \
    clang-format-22 \
    libclang-22-dev \
    && rm -rf /var/lib/apt/lists/*

# バージョン番号なしでLLVM 22系を呼べるようシンボリックリンクを作成
RUN for tool in clang clang++ clang-tidy clang-format opt llc llvm-dis llvm-as; do \
    ln -sf /usr/bin/${tool}-22 /usr/local/bin/${tool}; \
    done

# 3. llvm-cbe（LLVM IR -> C デコンパイラ）のビルドと配置
RUN git clone --depth 1 https://github.com/JuliaHubOSS/llvm-cbe.git /tmp/llvm-cbe && \
    mkdir -p /tmp/llvm-cbe/build && cd /tmp/llvm-cbe/build && \
    cmake -G Ninja \
      -DCMAKE_BUILD_TYPE=Release \
      -DLLVM_DIR=/usr/lib/llvm-22/lib/cmake/llvm \
      -DCMAKE_C_COMPILER=clang-22 \
      -DCMAKE_CXX_COMPILER=clang++-22 \
      .. && \
    ninja llvm-cbe && \
    install -m 755 tools/llvm-cbe/llvm-cbe /usr/local/bin/llvm-cbe && \
    rm -rf /tmp/llvm-cbe

# 4. 評価指標の計測・グラフ化用Python環境
RUN python3 -m venv /opt/venv && \
    /opt/venv/bin/pip install --no-cache-dir --upgrade pip && \
    /opt/venv/bin/pip install --no-cache-dir lizard pandas matplotlib

ENV PATH="/opt/venv/bin:/usr/local/bin:${PATH}"

WORKDIR /workspace
CMD ["/bin/bash"]
