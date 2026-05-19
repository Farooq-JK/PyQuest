(function () {
  const grid = JSON.parse(document.getElementById("level-grid").textContent);
  const feedback = document.getElementById("feedback");
  const tileSize = 64;
  let editor;
  let sceneRef;
  let robotSprite;
  let keySprite;
  let doorSprite;

  function csrfToken() {
    return document.cookie.split("; ").find((row) => row.startsWith("csrftoken="))?.split("=")[1] || "";
  }

  function tileCenter(pos) {
    return { x: pos[0] * tileSize + tileSize / 2, y: pos[1] * tileSize + tileSize / 2 };
  }

  function setFeedback(message, state) {
    feedback.className = "feedback" + (state ? ` ${state}` : "");
    feedback.textContent = message;
  }

  class MazeScene extends Phaser.Scene {
    constructor() { super("MazeScene"); }
    create() {
      sceneRef = this;
      this.cameras.main.setBackgroundColor("#ffffff");
      for (let y = 0; y < grid.height; y += 1) {
        for (let x = 0; x < grid.width; x += 1) {
          const rect = this.add.rectangle(x * tileSize + 32, y * tileSize + 32, 60, 60, 0xeef4ff);
          rect.setStrokeStyle(1, 0xd9e1ef);
        }
      }
      grid.walls.forEach((wall) => this.add.rectangle(wall[0] * tileSize + 32, wall[1] * tileSize + 32, 60, 60, 0x374151));
      if (grid.exit) {
        const exit = tileCenter(grid.exit);
        this.add.rectangle(exit.x, exit.y, 54, 54, 0x86efac);
        this.add.text(exit.x, exit.y, "EXIT", { fontSize: "13px", fontFamily: "Arial", color: "#14532d", fontStyle: "bold" }).setOrigin(.5);
      }
      if (grid.key) {
        const key = tileCenter(grid.key);
        keySprite = this.add.text(key.x, key.y, "K", { fontSize: "26px", fontFamily: "Arial", color: "#92400e", fontStyle: "bold" }).setOrigin(.5);
      }
      if (grid.door) {
        const door = tileCenter(grid.door);
        doorSprite = this.add.rectangle(door.x, door.y, 54, 54, 0xa16207);
        this.add.text(door.x, door.y, "D", { fontSize: "20px", fontFamily: "Arial", color: "#ffffff", fontStyle: "bold" }).setOrigin(.5);
      }
      const robot = tileCenter(grid.robot);
      robotSprite = this.add.circle(robot.x, robot.y, 22, 0xfacc15);
      this.add.text(robot.x, robot.y, "R", { fontSize: "18px", fontFamily: "Arial", color: "#111827", fontStyle: "bold" }).setOrigin(.5).setName("robotText");
    }
  }

  function resetRobot() {
    const robot = tileCenter(grid.robot);
    robotSprite.setPosition(robot.x, robot.y);
    const label = sceneRef.children.getByName("robotText");
    if (label) label.setPosition(robot.x, robot.y);
    if (keySprite) keySprite.setVisible(true);
    if (doorSprite) doorSprite.setFillStyle(0xa16207);
  }

  async function animateActions(actions) {
    resetRobot();
    const label = sceneRef.children.getByName("robotText");
    for (const action of actions) {
      if (action.position) {
        const target = tileCenter(action.position);
        await new Promise((resolve) => {
          sceneRef.tweens.add({ targets: [robotSprite, label], x: target.x, y: target.y, duration: 260, ease: "Sine.easeInOut", onComplete: resolve });
        });
      }
      if (action.type === "collect_key" && keySprite) keySprite.setVisible(false);
      if (action.type === "open_door" && doorSprite) doorSprite.setFillStyle(0xd1d5db);
    }
  }

  async function postJson(url, payload) {
    const response = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-CSRFToken": csrfToken() },
      body: JSON.stringify(payload),
    });
    const data = await response.json();
    if (!response.ok) throw data;
    return data;
  }

  document.getElementById("run-code").addEventListener("click", async () => {
    setFeedback("Running commands...", "");
    try {
      const data = await postJson(`/api/levels/${window.CODEQUEST_LEVEL_ID}/run/`, { code: editor.getValue() });
      await animateActions(data.actions);
      if (data.success) {
        setFeedback(`Level complete. XP awarded: ${data.xp}${data.bonus_xp ? " including bonus XP." : "."}`, "success");
      } else {
        setFeedback(data.message, "error");
      }
    } catch (error) {
      setFeedback(error.error || "Could not run the code.", "error");
    }
  });

  document.getElementById("hint-code").addEventListener("click", async () => {
    try {
      const data = await postJson(`/api/levels/${window.CODEQUEST_LEVEL_ID}/hint/`, { code: editor.getValue(), error: feedback.textContent });
      setFeedback(`${data.hint}\n\n${data.explanation}\n\n${data.encouragement}`, "");
    } catch (error) {
      setFeedback("The AI tutor could not create a hint yet.", "error");
    }
  });

  new Phaser.Game({
    type: Phaser.AUTO,
    width: grid.width * tileSize,
    height: grid.height * tileSize,
    parent: "game-canvas",
    scene: MazeScene,
  });

  require.config({ paths: { vs: "https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.49.0/min/vs" } });
  require(["vs/editor/editor.main"], function () {
    editor = monaco.editor.create(document.getElementById("editor"), {
      value: window.CODEQUEST_INITIAL_CODE,
      language: "python",
      theme: "vs-dark",
      minimap: { enabled: false },
      fontSize: 15,
      automaticLayout: true,
    });
  });
}());
