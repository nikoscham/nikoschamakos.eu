/* Table 2 of the post: how strong is the axis for a crop that adapts slowly? Run: node experiments/software-axis/wheat.js
 * From the equations of Kirkpatrick and Barton (1997): at a steady front the crop lags behind the climate by speed x b / k degrees,
 * so the farmers go north slower by sqrt(1 + (U b / (k w))^2). */
const a = 0.02, D = 15.4;               // growth of the farmers per year, and how far they move, km2 per year
const U = 2 * Math.sqrt(a * D);         // speed where the climate does not change: 1.1 km per year
const b = 0.007, w = 5;                 // the climate changes by 0.7 C every 100 km; the crop tolerates 5 C
const axis = (half) => { const k = Math.LN2 / half; return Math.sqrt(1 + ((U * b) / (k * w)) ** 2); }; // half: years to close half of the gap
if (require.main === module) for (const half of [10, 140, 200, 500]) console.log(`${half} years: ${axis(half).toFixed(4)}`);
module.exports = { axis };
