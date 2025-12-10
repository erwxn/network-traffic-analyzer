from scapy.all import *
from rich.console import Console
from rich.theme import Theme
from rich.panel import Panel
import sys
custom_theme = Theme({
    "tcp": "bold green",
    "udp": "bold purple",
    "src": "bold yellow",
    "dst": "bold magenta",
    "info": "white",
    "header": "bold black on white",
    "watermark": "italic cyan"
})
console = Console(theme=custom_theme)

def get_packet_info(packet):
    src = "N/A"
    dst = "N/A"
    proto = "OTHER"
    style = "white"
    info = packet.summary()

    if len(info) > 60:
        info = info[:57] + "..."

    if IP in packet:
        src = packet[IP].src
        dst = packet[IP].dst
    
    if TCP in packet:
        proto = "TCP"
        style = "tcp"
        src = f"{src}:{packet[TCP].sport}"
        dst = f"{dst}:{packet[TCP].dport}"
    elif UDP in packet:
        proto = "UDP"
        style = "udp"
        src = f"{src}:{packet[UDP].sport}"
        dst = f"{dst}:{packet[UDP].dport}"
        
    return src, dst, proto, style, info

def packet_callback(packet):
    src, dst, proto, style, info = get_packet_info(packet)
    
    console.print(
        f"[{style}]{proto: <5}[/] | "
        f"[src]{src: <21}[/] -> "
        f"[dst]{dst: <21}[/] | "
        f"[dim]{info}[/]"
    )

def start_sniffer(count=10):
    print("\033c", end="") 
    
    console.print(Panel.fit(
        "[bold yellow]NETWORK TRAFFIC SNIFFER[/bold yellow]\n"
        "[watermark]Dev: Rayane/Erwxn[/watermark]",
        border_style="blue",
        padding=(0, 4)
    ))
    console.print(f"Capture de [bold]{count}[/bold] paquets en cours...\n")
    header_text = f" {'PROTO': <5} | {'SOURCE': <21} -> {'DESTINATION': <21} | {'INFO': <20}"
    console.print(f"[header]{header_text}[/]")
    sniff(prn=packet_callback, count=count, store=0)
    console.rule(f"[watermark]Rayane/Erwxn - Fin de capture[/watermark]")
if __name__ == "__main__":
    try:
        start_sniffer(count=10)
    except PermissionError:
        console.print("[bold red]Erreur :[/] Lancez le script avec sudo ou en administrateur.")
