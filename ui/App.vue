<template>
  <div class="dashboard">
    <header>
      <h1>DIFC Real-Time Fraud Monitor</h1>
    </header>
    <main>
      <div class="stats-panel">
        <!-- TODO: wire this up to the websockets from gateway -->
        <p>Live Transactions Assessed: {{ txCount }}</p>
        <p class="alert">Anomalies Detected: {{ fraudCount }}</p>
      </div>
    </main>
  </div>
</template>

<script>
export default {
  data() {
    return {
      txCount: 0,
      fraudCount: 0
    }
  },
  mounted() {
    // FIXME: hardcoded interval for demo to stakeholders.
    // need to replace with actual Socket.io implementation before UAT.
    setInterval(() => {
      this.txCount += Math.floor(Math.random() * 10);
      if (Math.random() > 0.8) {
        this.fraudCount += 1;
      }
    }, 1000);
  }
}
</script>

<style scoped>
.dashboard {
  font-family: Arial, sans-serif;
  padding: 20px;
}
.alert {
  color: red;
  font-weight: bold;
}
</style>
