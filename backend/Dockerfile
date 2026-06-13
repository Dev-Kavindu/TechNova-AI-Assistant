# =========================================================
# Stage 1: Build Stage (ලොකු පැකේජ් ටික CPU විදිහට බාන තැන)
# =========================================================
FROM python:3.11-slim AS builder

WORKDIR /app

# බිල්ඩ් එකට විතරක් අවශ්‍ය ටූල්ස් ටික දාගන්නවා
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gcc \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# 1. මේකෙන් ඩොකර් එක ඇතුළේ ලයිට්වේට් CPU Torch එක බාගන්නවා
RUN pip install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# 2. ඉතිරි පැකේජ් ටික නිල සර්වර් එකෙන් බානවා (Timeout සහ Retries උපරිම කරලා)
# (--user කෑල්ල අයින් කරලා තියෙන්නේ ඔක්කොම එකම තැනකට ඉන්ස්ටෝල් වෙන්න)
RUN pip install --no-cache-dir --timeout=1000 --retries=10 --index-url https://pypi.org/simple -r requirements.txt

# =========================================================
# Stage 2: Runtime Stage (AWS එකට යන සැහැල්ලු ෆයිනල් ඉමේජ් එක)
# =========================================================
FROM python:3.11-slim AS runner

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# 🛠️ පළමු ස්ටේජ් එකේ ඉන්ස්ටෝල් වෙච්ච සේරම පැකේජ් ටික කෙලින්ම මෙහාට කොපි කරනවා
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# දුවන්න අවශ්‍ය curl විතරක් දාගන්නවා
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# කෝඩ් ටික කොපි කරනවා
COPY . .

EXPOSE 8000

# Health check එක
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/docs || exit 1

# ඇප් එක ਰන් කරනවා
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]