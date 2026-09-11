"""Senior-Staff level question bank for the PANW SASE/SD-WAN SQA interview.

Each question lists expected_concepts: lowercase keywords/phrases that a
strong answer should mention. This is intentionally simple keyword matching
for v0.1 -- an LLM provider can later replace this with semantic grading.
"""

from models import Difficulty, Domain, Question

QUESTIONS: tuple[Question, ...] = (
    # ---------------- Networking Fundamentals ----------------
    Question(
        question_id="net-01",
        domain=Domain.NETWORKING_FUNDAMENTALS,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "You see a burst of gratuitous ARP replies on a customer's LAN "
            "segment right before intermittent packet loss starts. As the "
            "senior SQA engineer, walk me through how you'd isolate whether "
            "this is a legitimate failover (e.g. VRRP/HSRP) or an ARP "
            "spoofing/loop issue, and what test harness you'd build to "
            "reproduce it reliably."
        ),
        expected_concepts=(
            "gratuitous arp",
            "mac address table",
            "vrrp",
            "hsrp",
            "tcpdump",
            "wireshark",
            "reproduce",
            "pcap",
        ),
        follow_up=(
            "How would you differentiate this from a broadcast storm caused "
            "by a switching loop, and what STP state would you check?"
        ),
    ),
    Question(
        question_id="net-02",
        domain=Domain.NETWORKING_FUNDAMENTALS,
        difficulty=Difficulty.CORE,
        prompt=(
            "Explain the difference between TCP and UDP at a level you'd "
            "use to justify a test-plan decision -- when would you insist "
            "on UDP-specific test coverage for a security/SD-WAN product?"
        ),
        expected_concepts=(
            "connection-oriented",
            "connectionless",
            "retransmission",
            "ordering",
            "real-time",
            "voip",
            "packet loss",
        ),
    ),
    # ---------------- Routing ----------------
    Question(
        question_id="route-01",
        domain=Domain.ROUTING,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "A customer reports a routing black hole after an OSPF area "
            "redesign spanning ABRs. As a senior/staff SQA engineer, what "
            "test scenarios and topology would you design to validate LSA "
            "propagation, area boundary summarization, and convergence "
            "time regressions?"
        ),
        expected_concepts=(
            "lsa",
            "abr",
            "convergence",
            "summarization",
            "area",
            "spf",
            "topology",
        ),
        follow_up=(
            "How would this test differ if the customer used BGP with "
            "route reflectors instead of OSPF areas?"
        ),
    ),
    Question(
        question_id="route-02",
        domain=Domain.ROUTING,
        difficulty=Difficulty.CORE,
        prompt=(
            "Compare BGP, OSPF, and EIGRP from a test-design perspective -- "
            "what metric or convergence behavior differences would drive "
            "different test cases for each?"
        ),
        expected_concepts=(
            "path vector",
            "link state",
            "distance vector",
            "convergence",
            "metric",
            "as path",
        ),
    ),
    # ---------------- VPN ----------------
    Question(
        question_id="vpn-01",
        domain=Domain.VPN,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "Design a test strategy for validating IPSec IKEv2 rekey "
            "behavior under a simulated WAN link flap (SD-WAN failover "
            "scenario). What failure modes would you specifically target?"
        ),
        expected_concepts=(
            "ike",
            "rekey",
            "sa",
            "esp",
            "dead peer detection",
            "dpd",
            "failover",
            "phase 1",
            "phase 2",
        ),
        follow_up=(
            "How would SSL VPN test design differ from IPSec site-to-site "
            "in terms of what you'd validate?"
        ),
    ),
    Question(
        question_id="vpn-02",
        domain=Domain.VPN,
        difficulty=Difficulty.CORE,
        prompt=(
            "Explain the difference between ESP and AH in IPSec, and why "
            "this matters for a test engineer validating NAT traversal."
        ),
        expected_concepts=(
            "encapsulating security payload",
            "authentication header",
            "encryption",
            "nat-t",
            "nat traversal",
            "udp 4500",
        ),
    ),
    # ---------------- Networking Features ----------------
    Question(
        question_id="feat-01",
        domain=Domain.NETWORKING_FEATURES,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "You need to validate multicast traffic delivery across an "
            "SD-WAN overlay with IPv6 dual-stack enabled. What test matrix "
            "would you build, and what are the top 3 failure modes you'd "
            "expect at scale?"
        ),
        expected_concepts=(
            "igmp",
            "pim",
            "dual-stack",
            "overlay",
            "scale",
            "multicast",
        ),
    ),
    Question(
        question_id="feat-02",
        domain=Domain.NETWORKING_FEATURES,
        difficulty=Difficulty.CORE,
        prompt=(
            "Explain how NAT and DHCP interactions can create hard-to-"
            "reproduce customer bugs, and how you would design tests to "
            "catch them before release."
        ),
        expected_concepts=(
            "nat",
            "dhcp",
            "lease",
            "port exhaustion",
            "translation table",
            "reproduce",
        ),
    ),
    # ---------------- SASE / SD-WAN ----------------
    Question(
        question_id="sase-01",
        domain=Domain.SASE_SDWAN,
        difficulty=Difficulty.EXPERT,
        prompt=(
            "Design an end-to-end test plan for validating SD-WAN path "
            "selection and failover under SLA degradation (jitter/latency/"
            "packet loss) across overlay and underlay links, including how "
            "you'd inject controlled impairment and measure failover time."
        ),
        expected_concepts=(
            "overlay",
            "underlay",
            "sla",
            "path selection",
            "failover",
            "jitter",
            "latency",
            "packet loss",
            "impairment",
        ),
        follow_up=(
            "How would you incorporate Zero Trust policy enforcement "
            "checks into this same test plan?"
        ),
    ),
    Question(
        question_id="sase-02",
        domain=Domain.SASE_SDWAN,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "Explain how NGFW and CASB fit into a SASE architecture, and "
            "what test considerations are unique to validating a CASB "
            "integration versus a traditional on-prem firewall rule set."
        ),
        expected_concepts=(
            "ngfw",
            "casb",
            "zero trust",
            "cloud",
            "policy enforcement",
        ),
    ),
    # ---------------- QA / System Testing ----------------
    Question(
        question_id="qa-01",
        domain=Domain.QA_SYSTEM_TESTING,
        difficulty=Difficulty.EXPERT,
        prompt=(
            "You're asked to scale-test an SD-WAN controller managing "
            "5,000+ branch devices. Walk me through your test strategy: "
            "traffic generation tools, failure injection, and how you'd "
            "characterize performance degradation versus a hard failure."
        ),
        expected_concepts=(
            "scale",
            "traffic generation",
            "ixia",
            "spirent",
            "breakingpoint",
            "failure injection",
            "performance",
            "degradation",
        ),
    ),
    Question(
        question_id="qa-02",
        domain=Domain.QA_SYSTEM_TESTING,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "Describe your root-cause-analysis process for a P1 customer "
            "issue that only reproduces intermittently in scale/performance "
            "testing. What evidence do you collect before engineering "
            "handoff?"
        ),
        expected_concepts=(
            "pcap",
            "log analysis",
            "reproduce",
            "root cause",
            "handoff",
            "intermittent",
        ),
    ),
    # ---------------- Python Automation ----------------
    Question(
        question_id="py-01",
        domain=Domain.PYTHON_AUTOMATION,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "Design the architecture of a Python automation framework for "
            "validating REST/WSAPI-driven network security workflows at "
            "scale. What layers would you build, and how would you keep it "
            "maintainable as protocol coverage grows?"
        ),
        expected_concepts=(
            "page object",
            "modular",
            "fixture",
            "rest api",
            "ci/cd",
            "layers",
            "maintainable",
        ),
    ),
    Question(
        question_id="py-02",
        domain=Domain.PYTHON_AUTOMATION,
        difficulty=Difficulty.CORE,
        prompt=(
            "How do you structure pytest fixtures and markers to support "
            "both quick sanity runs and full regression runs from the same "
            "codebase?"
        ),
        expected_concepts=(
            "fixture",
            "marker",
            "scope",
            "sanity",
            "regression",
            "parametrize",
        ),
    ),
    # ---------------- AI ----------------
    Question(
        question_id="ai-01",
        domain=Domain.AI,
        difficulty=Difficulty.ADVANCED,
        prompt=(
            "The JD mentions AI-assisted QA using tools like Claude, and "
            "preferred experience with MCP, Skills, and AI Agents. Describe "
            "a concrete way you'd use an AI agent with tool-calling to "
            "accelerate root-cause analysis of a network test failure."
        ),
        expected_concepts=(
            "agent",
            "tool calling",
            "mcp",
            "root cause",
            "log analysis",
            "automation",
        ),
        follow_up=(
            "What guardrails would you put in place so the agent's "
            "conclusions are trustworthy and not hallucinated?"
        ),
    ),
    Question(
        question_id="ai-02",
        domain=Domain.AI,
        difficulty=Difficulty.CORE,
        prompt=(
            "How have you used Claude/Copilot/ChatGPT day-to-day in your "
            "SDET work, and what's one place you deliberately did NOT "
            "trust AI output without verification?"
        ),
        expected_concepts=(
            "code review",
            "test generation",
            "verification",
            "hallucination",
            "debugging",
        ),
    ),
)


def questions_for_domain(domain: Domain) -> tuple[Question, ...]:
    return tuple(q for q in QUESTIONS if q.domain == domain)


def question_by_id(question_id: str) -> Question | None:
    for q in QUESTIONS:
        if q.question_id == question_id:
            return q
    return None
