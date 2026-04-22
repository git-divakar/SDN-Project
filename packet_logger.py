from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import MAIN_DISPATCHER, set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import packet
from ryu.lib.packet import ethernet, ipv4, tcp, udp

class PacketLogger(app_manager.RyuApp):
    OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

    @set_ev_cls(ofp_event.EventOFPPacketIn, MAIN_DISPATCHER)
    def packet_in_handler(self, ev):
        msg = ev.msg
        datapath = msg.datapath
        pkt = packet.Packet(msg.data)

        eth = pkt.get_protocol(ethernet.ethernet)
        ip = pkt.get_protocol(ipv4.ipv4)
        t = pkt.get_protocol(tcp.tcp)
        u = pkt.get_protocol(udp.udp)

        print("\n--- Packet Received ---")

        # Ethernet Info
        if eth:
            print(f"MAC Src: {eth.src} → MAC Dst: {eth.dst}")

        # IP Info
        if ip:
            print(f"IP Src: {ip.src} → IP Dst: {ip.dst}")

        # Protocol Identification
        if t:
            print(f"Protocol: TCP | Src Port: {t.src_port} → Dst Port: {t.dst_port}")
        elif u:
            print(f"Protocol: UDP | Src Port: {u.src_port} → Dst Port: {u.dst_port}")
        else:
            print("Protocol: Other")
