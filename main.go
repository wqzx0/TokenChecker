package main

import (
	"bufio"
	"fmt"
	"os"
	"regexp"
	"strings"
	"time"
)

const version = "5.0.0"
const banner = `
 █     █░▒██   ██▒    ▄████▄   ██░ ██ ▓█████  ▄████▄   ██ ▄█▀▓█████  ██▀███
▓█░ █ ░█░▒▒ █ █ ▒░   ▒██▀ ▀█  ▓██░ ██▒▓█   ▀ ▒██▀ ▀█   ██▄█▒ ▓█   ▀ ▓██ ▒ ██▒
▒█░ █ ░█ ░░  █   ░   ▒▓█    ▄ ▒██▀▀██░▒███   ▒▓█    ▄ ▓███▄░ ▒███   ▓██ ░▄█ ▒
░█░ █ ░█  ░ █ █ ▒    ▒▓▓▄ ▄██▒░▓█ ░██ ▒▓█  ▄ ▒▓▓▄ ▄██▒▓██ █▄ ▒▓█  ▄ ▒██▀▀█▄
░░██▒██▓ ▒██▒ ▒██▒   ▒ ▓███▀ ░░▓█▒░██▓░▒████▒▒ ▓███▀ ░▒██▒ █▄░▒████▒░██▓ ▒██▒
░ ▓░▒ ▒  ▒▒ ░ ░▓ ░   ░ ░▒ ▒  ░ ▒ ░░▒░▒░░ ▒░ ░░ ░▒ ▒  ░▒ ▒▒ ▓▒░░ ▒░ ░░ ▒▓ ░▒▓░
  ▒ ░ ░  ░░   ░▒ ░     ░  ▒    ▒ ░▒░ ░ ░ ░  ░  ░  ▒   ░ ░▒ ▒░ ░ ░  ░  ░▒ ░ ▒░
  ░   ░   ░    ░     ░         ░  ░░ ░   ░   ░        ░ ░░ ░    ░     ░░   ░
    ░     ░    ░     ░ ░       ░  ░  ░   ░  ░░ ░      ░  ░      ░  ░   ░
                     ░                       ░
`
const reset = "\x1b[0m"

var pattern = regexp.MustCompile(`^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$`)

func gradient(s string) {
	for _, line := range strings.Split(s, "\n") {
		chars := []rune(line)
		width := len(chars) - 1
		if width < 1 {
			width = 1
		}
		for i, c := range chars {
			t := float64(i) / float64(width)
			fmt.Printf("\x1b[38;2;%d;0;%dm%c", int(255-125*t), int(60+130*t), c)
		}
		fmt.Println(reset)
	}
}
func header() {
	fmt.Print("\x1b[2J\x1b[H")
	gradient(banner)
	gradient("Discord Token Checker | v" + version)
	fmt.Println("\x1b[90mDeveloped by WQZX" + reset)
	gradient(strings.Repeat("─", 80))
	fmt.Println("\n  \x1b[32m●\x1b[0m SYSTEM ONLINE\n  Mode: Local Format Validation\n  Auto Reset: \x1b[32mEnabled\x1b[0m\n")
}
func animate(message string, duration time.Duration, color string) {
	frames := []rune("⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏")
	end := time.Now().Add(duration)
	for i := 0; time.Now().Before(end); i++ {
		fmt.Printf("\r%s%c%s %s", color, frames[i%len(frames)], reset, message)
		time.Sleep(80 * time.Millisecond)
	}
	fmt.Print("\r\x1b[2K")
}
func main() {
	scanner := bufio.NewScanner(os.Stdin)
	for {
		header()
		fmt.Print("  \x1b[32m┌──(wqzx@checker)─[~/main]\n  └─$\x1b[0m TOKEN \x1b[35m> \x1b[0m")
		if !scanner.Scan() {
			break
		}
		token := strings.TrimSpace(scanner.Text())
		if strings.EqualFold(token, "exit") {
			break
		}
		if token == "" {
			continue
		}
		header()
		animate("Analyzing token format...", 1200*time.Millisecond, "\x1b[35m")
		valid := pattern.MatchString(token)
		runes := []rune(token)
		half := len(runes) / 2
		visible := regexp.MustCompile(`[^A-Za-z0-9_.-]`).ReplaceAllString(string(runes[:half]), "*")
		masked := visible + strings.Repeat("*", len(runes)-half)
		token = ""
		header()
		stamp := time.Now().Format("15:04:05")
		fmt.Printf("\x1b[35m[%s] \x1b[34m[INFO] \x1b[90mToken analysis completed.%s\n", stamp, reset)
		color, result := "\x1b[31m", "INVALID FORMAT"
		if valid {
			color, result = "\x1b[32m", "VALID FORMAT"
		}
		fmt.Printf("\x1b[35m[%s] \x1b[34m[INFO] %s%-15s \x1b[36m[%s]%s\n\n", stamp, color, result, masked, reset)
		for i := 3; i > 0; i-- {
			animate(fmt.Sprintf("Refreshing in %ds...", i), time.Second, color)
		}
	}
	fmt.Println("Session terminated.")
}
