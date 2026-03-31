document.addEventListener("DOMContentLoaded", function () {
  const titleInput = document.querySelector(".input-title");

  if (titleInput && !document.querySelector(".edit-page")) {
    titleInput.focus();
  }

  if (titleInput) {
    titleInput.addEventListener("keypress", function (e) {
      if (e.key === "Enter" && !e.shiftKey) {
        this.closest("form").submit();
      }
    });

    const counter = document.createElement("small");
    counter.style.color = "#6b7280";
    counter.style.float = "right";
    counter.style.fontSize = "0.75rem";
    titleInput.parentNode.appendChild(counter);

    titleInput.addEventListener("input", function () {
      const remaining = 200 - titleInput.value.length;
      counter.textContent = remaining + " rakstzīmes atlikušas";
      counter.style.color = remaining < 20 ? "#ef4444" : "#6b7280";
    });
  }

  document.querySelectorAll(".task-card").forEach(function (card, index) {
    card.style.opacity = "0";
    card.style.transform = "translateY(10px)";
    setTimeout(function () {
      card.style.transition = "opacity 0.3s ease, transform 0.3s ease";
      card.style.opacity = "1";
      card.style.transform = "translateY(0)";
    }, index * 50);
  });
});
