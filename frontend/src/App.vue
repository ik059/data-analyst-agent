<script lang="ts">
import { defineComponent } from 'vue'
import { Bar } from 'vue-chartjs'
import { BarElement, CategoryScale, Chart, LinearScale, Tooltip } from 'chart.js'

Chart.register(BarElement, CategoryScale, LinearScale, Tooltip)

type Cell = string | number | null

type AskResponse = {
  answer: string
  sql: string
  columns: string[]
  rows: Cell[][]
}

const EXAMPLES = [
  'How many orders were there per month in 2017?',
  'What are the top 5 product categories by revenue, in English?',
  'Which state has the most customers?',
]

export default defineComponent({
  components: { Bar },
  data() {
    return {
      question: '',
      result: null as AskResponse | null,
      error: '',
      loading: false,
      chartColumn: 1,
      examples: EXAMPLES,
      tempQuestion:'',
      chartOptions: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { grid: { display: false } },
          y: { beginAtZero: true, grid: { color: '#e8ecea' } },
        },
      },
    }
  },
  computed: {
    numberColumns(): number[] {
      if (!this.result) return []
      const { columns, rows } = this.result
      return columns
        .map((_, index) => index)
        .filter((index) => index > 0 && rows.every((row) => !Number.isNaN(Number(row[index]))))
    },
    chartData() {
      if (!this.result || this.result.rows.length < 2) return null
      const { columns, rows } = this.result

      const index = this.numberColumns.includes(this.chartColumn)
        ? this.chartColumn
        : this.numberColumns[0]
      if (index === undefined) return null

      return {
        index,
        labels: rows.map((row) => this.format(row[0])),
        datasets: [
          {
            label: columns[index],
            data: rows.map((row) => Number(row[index])),
            backgroundColor: '#14614a',
            borderRadius: 4,
            maxBarThickness: 56,
          },
        ],
      }
    },
  },
  methods: {
    format(value: Cell | undefined) {
      if (value === null || value === undefined) return '–'
      return String(value).replace('T00:00:00', '').replace('T', ' ')
    },
    askExample(example: string) {
      this.question = example
      this.send()
    },
    async send() {
      this.loading = true
      this.error = ''
      this.result = null
      this.chartColumn = 1
      try {
        const response = await fetch('/ask', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ question: this.question }),
        })
        const data = await response.json()
        if (response.ok) this.result = data as AskResponse
        else this.error = String(data.detail)
      } catch {
        this.error = 'Something went wrong!'
      } finally {
        this.loading = false
        this.tempQuestion = this.question
        this.question = ''
      }
    },
  },
})
</script>

<template>
  <main>
    <header>
      <h1>Talk to your data</h1>
      <p>Ask about 100,000 real orders from a Brazilian online shop.</p>
    </header>

    <form @submit.prevent="send">
      <input
        v-model="question"
        type="text"
        aria-label="Your question"
        placeholder="Ask a question about the shop"
        required
      />
      <button type="submit" :disabled="loading">{{ loading ? 'Thinking...' : 'Ask' }}</button>
    </form>

    <div v-if="!result && !loading" class="examples">
      <button v-for="example in examples" :key="example" type="button" @click="askExample(example)">
        {{ example }}
      </button>
    </div>

    <p v-if="loading" class="status" role="status">Writing the SQL and asking the database...</p>
    <p v-if="error" class="error" role="alert">{{ error }}</p>

    <section v-if="result">
      <p class="answer">{{ tempQuestion }}</p>
      <p class="answer">{{ result.answer }}</p>

      <div v-if="chartData" class="card">
        <div v-if="numberColumns.length > 1" class="tabs">
          <button
            v-for="index in numberColumns"
            :key="index"
            type="button"
            :class="{ active: index === chartData.index }"
            @click="chartColumn = index"
          >
            {{ result.columns[index] }}
          </button>
        </div>
        <div class="chart">
          <Bar :data="chartData" :options="chartOptions" />
        </div>
      </div>

      <div v-if="result.rows.length" class="card table">
        <table>
          <thead>
            <tr>
              <th
                v-for="(column, i) in result.columns"
                :key="i"
                :class="{ number: numberColumns.includes(i) }"
              >
                {{ column }}
              </th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(row, i) in result.rows" :key="i">
              <td v-for="(value, j) in row" :key="j" :class="{ number: numberColumns.includes(j) }">
                {{ format(value) }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <details class="card" open>
        <summary>SQL used for this answer</summary>
        <pre>{{ result.sql }}</pre>
      </details>
    </section>
    <footer>
      Built by Ibrahim ·
      <a href="https://github.com/ik059/data-analyst-agent" target="_blank" rel="noopener">GitHub</a>
    </footer>
  </main>
</template>

<style scoped>
main {
  max-width: 800px;
  margin: 0 auto;
  padding: 56px 20px 80px;
}

h1 {
  margin: 0;
  font-size: 2rem;
  line-height: 1.2;
  letter-spacing: -0.02em;
}

header p {
  margin: 8px 0 28px;
  color: var(--muted);
}

/* Question bar */
form {
  display: flex;
  gap: 8px;
}

input {
  flex: 1;
  min-width: 0;
  padding: 12px 16px;
  border: 1px solid purple;
  border-radius: 8px;
  background: var(--card);
}

form button {
  padding: 12px 24px;
  border: 0;
  border-radius: 8px;
  background: var(--accent);
  color: white;
  font-weight: 600;
  cursor: pointer;
}

form button:disabled {
  opacity: 0.6;
  cursor: wait;
}

/* Example questions */
.examples {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 4px;
  margin-top: 16px;
}

.examples button {
  padding: 6px 0;
  border: 0;
  background: none;
  color: var(--accent);
  text-align: left;
  cursor: pointer;
}

.examples button:hover {
  text-decoration: underline;
}

/* Messages */
.status {
  margin-top: 24px;
  color: var(--muted);
}

.error {
  margin-top: 24px;
  color: var(--danger);
}

.answer {
  margin: 32px 0 24px;
  font-size: 1.25rem;
  overflow-wrap: anywhere;
}

/* Results */
.card {
  margin-top: 16px;
  padding: 20px;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--card);
}

.chart {
  position: relative;
  height: 280px;
}

.tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  margin-bottom: 16px;
}

.tabs button {
  padding: 6px 12px;
  border: 0;
  border-radius: 6px;
  background: none;
  color: var(--muted);
  cursor: pointer;
}

.tabs button.active {
  background: var(--accent-soft);
  color: var(--accent);
  font-weight: 600;
}

.table {
  max-height: 400px;
  padding: 0;
  overflow: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.925rem;
}

th,
td {
  padding: 10px 20px;
  border-bottom: 1px solid var(--line);
  text-align: left;
  white-space: nowrap;
}

th {
  position: sticky;
  top: 0;
  background: var(--card);
  color: var(--muted);
  font-weight: 600;
}

tbody tr:last-child td {
  border-bottom: 0;
}

.number {
  text-align: right;
  font-variant-numeric: tabular-nums;
}

summary {
  color: var(--muted);
  cursor: pointer;
}

pre {
  margin: 12px 0 0;
  font-family: ui-monospace, Menlo, monospace;
  font-size: 0.85rem;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}
footer {
  margin-top: 64px;
  padding-top: 16px;
  border-top: 1px solid var(--line);
  color: var(--muted);
  font-size: 0.875rem;
}

footer a {
  color: var(--accent);
}
</style>
