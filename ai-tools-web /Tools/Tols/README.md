<!DOCTYPE html>
<html lang="om">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AI Tools</title>
</head>
<body>
  <h2>AI Script Generator</h2>
  <textarea id="prompt" rows="4" cols="35" placeholder="Mata-duree viidiyoo barreessi..."></textarea><br /><br />
  <button onclick="genScript()">AI Script Uumi</button>
  <pre id="out"></pre>

  <script>
    async function genScript() {
      const prompt = document.getElementById("prompt").value;
      const res = await fetch("https://BACKEND_KEE.onrender.com/api/script", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ prompt })
      });
      const data = await res.json();
      document.getElementById("out").textContent = data.script;
    }
  </script>
</body>
</html>
