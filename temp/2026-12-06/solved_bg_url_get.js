// 1
performance.clearResourceTimings();

// 2
const urls = [...new Set(
    performance.getEntriesByType("resource")
        .map(e => e.name)
        .filter(url => url.includes("cdn.solved.ac/profile-bg/"))
)];

console.log(urls);
console.log("Count:", urls.length);
copy(urls.join("\n"));

// 실패