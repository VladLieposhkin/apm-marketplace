<!--
  The course voyage chart (public/voyage-map.svg, the chart without its boat), with a boat that sails to the next island on each click.
  Pass the slide click count as "step" (0 = Setup Harbour ... 4 = Demo Day Cove).
  In a PDF export or print, where clicks can't be shown, it lists every week instead.
-->
<script setup lang="ts">
import { computed } from "vue"
import { useNav } from "@slidev/client"

const props = defineProps<{ step: number }>()
const { isPrintMode } = useNav()

const islands = [
  { x: 110, y: 300 }, { x: 340, y: 170 }, { x: 580, y: 290 }, { x: 820, y: 160 }, { x: 1060, y: 280 },
]
// Where the boat moors at each island, clear of the labels.
const moorings = [
  { x: 206, y: 284 }, { x: 436, y: 150 }, { x: 676, y: 270 }, { x: 916, y: 140 }, { x: 900, y: 290 },
]
const legs = [
  { icon: "⚓", when: "Before week 1", theme: "Ready to start", line: "Tools installed, forks cloned, the app running" },
  { icon: "🏝️", when: "Week 1", theme: "First delivery", line: "Deliver a real issue on day one, then make the pack your own" },
  { icon: "📜", when: "Week 2", theme: "Spec to proof", line: "Say what done means, then prove you got there" },
  { icon: "🛡️", when: "Week 3", theme: "Guards and efficiency", line: "Rules into code, fewer tokens, issues it wasn't built for" },
  { icon: "🎉", when: "Week 4", theme: "Level up and show off", line: "A bigger improvement, a final grade and a demo" },
]
const i = computed(() => (isPrintMode.value ? 0 : Math.max(0, Math.min(4, props.step ?? 0))))
const boat = computed(() => moorings[i.value])
const here = computed(() => islands[i.value])
const leg = computed(() => legs[i.value])
</script>

<template>
  <div class="voyage-map" :class="{ print: isPrintMode }">
    <div class="chart-wrap">
    <img src="/voyage-map.svg" class="chart" alt="A sea chart with a dashed route: Setup Harbour before week 1, First Landing in week 1, Proof Point in week 2, Guardrail Reef in week 3, and Demo Day Cove in week 4" />
    <svg class="overlay" viewBox="0 0 1200 420" aria-hidden="true">
      <!-- Where we are now -->
      <ellipse v-if="!isPrintMode" class="here" :cx="here.x" :cy="here.y + 4" rx="100" ry="36" fill="none" stroke="#d99a1e" stroke-width="7" stroke-dasharray="14 10" />

      <!-- The boat -->
      <g class="boat-pos" :style="{ transform: `translate(${boat.x}px, ${boat.y}px)` }">
        <g transform="scale(0.8)">
          <g class="map-bob">
            <path d="M0 30 h80 l-14 20 h-54 z" fill="#a8461f"/>
            <rect x="38" y="-28" width="4" height="58" fill="#1d2a33"/>
            <path d="M44 -24 l30 46 h-30 z" fill="#ffffff" stroke="#e6d4b0" stroke-width="2" stroke-linejoin="round"/>
            <path d="M36 -16 l-26 38 h26 z" fill="#f6c453" stroke="#e6d4b0" stroke-width="2" stroke-linejoin="round"/>
            <path d="M42 -28 l16 6 l-16 6 z" fill="#0b5c8a"/>
          </g>
        </g>
      </g>
    </svg>
    </div>

    <div v-if="isPrintMode" class="all-legs">
      <div v-for="l in legs" :key="l.when" class="leg">
        <span class="leg-icon">{{ l.icon }}</span>
        <span class="leg-when">{{ l.when }}</span>
        <span class="leg-theme">{{ l.theme }}</span>
        <span class="leg-line">{{ l.line }}</span>
      </div>
    </div>

    <Transition v-else name="leg" mode="out-in">
      <div :key="i" class="leg">
        <span class="leg-icon">{{ leg.icon }}</span>
        <span class="leg-when">{{ leg.when }}</span>
        <span class="leg-theme">{{ leg.theme }}</span>
        <span class="leg-line">{{ leg.line }}</span>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.chart-wrap { position: relative; max-width: 820px; margin: 0 auto; }
.chart { display: block; width: 100%; height: auto; border-radius: 14px; }
.overlay { position: absolute; left: 0; top: 0; width: 100%; height: 100%; overflow: visible; }

.boat-pos { transition: transform 1.3s cubic-bezier(0.45, 0, 0.25, 1); }
.map-bob {
  transform-box: fill-box;
  transform-origin: 50% 100%;
  animation: map-bob 2.8s ease-in-out infinite;
}
@keyframes map-bob {
  0%, 100% { transform: translateY(0) rotate(-3deg); }
  50% { transform: translateY(5px) rotate(3deg); }
}

.here {
  transition: cx 1.3s cubic-bezier(0.45, 0, 0.25, 1), cy 1.3s cubic-bezier(0.45, 0, 0.25, 1);
  animation: pulse 1.8s ease-in-out infinite;
}
@keyframes pulse {
  0%, 100% { opacity: 0.45; }
  50% { opacity: 1; }
}

.leg {
  margin-top: 0.9rem;
  display: flex;
  align-items: baseline;
  gap: 0.75rem;
  background: #f7eedc;
  border-left: 5px solid #a8461f;
  border-radius: 0 10px 10px 0;
  padding: 0.6rem 1rem;
}
.leg-icon { font-size: 1.4rem; }
.leg-when { font-size: 0.75rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #a8461f; }
.leg-theme { font-weight: 700; color: #08425f; font-size: 1.05rem; }
.leg-line { color: #1d2a33; font-size: 0.95rem; }

.print .chart-wrap { max-width: 520px; }
.all-legs { margin-top: 0.5rem; display: grid; gap: 0.3rem; }
.all-legs .leg { margin-top: 0; padding: 0.25rem 0.8rem; gap: 0.6rem; }
.all-legs .leg-icon { font-size: 1rem; width: 1.4rem; }
.all-legs .leg-when { width: 8rem; flex: none; white-space: nowrap; }
.all-legs .leg-theme { font-size: 0.9rem; width: 10.5rem; flex: none; }
.all-legs .leg-line { font-size: 0.82rem; }

.leg-enter-active, .leg-leave-active { transition: opacity 0.35s ease, transform 0.35s ease; }
.leg-enter-from { opacity: 0; transform: translateY(10px); }
.leg-leave-to { opacity: 0; transform: translateY(-10px); }

@media (prefers-reduced-motion: reduce) {
  .boat-pos, .here { transition: none; }
  .map-bob, .here { animation: none; }
}
</style>
