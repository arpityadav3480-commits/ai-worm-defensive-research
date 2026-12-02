/*
   Topic 1 - AI Container-Network Worm  [CONCEPTUAL]
   YARA rule: flags a script/artifact that combines container-propagation
   primitives (SA token read + orchestrator API/socket use + pod scheduling).
   This detects TOOLING TRAITS in a found artifact; it is not malware.
   Author: Arpit Yadav (Intern 2415)
*/

rule Conceptual_Container_Network_Worm_Traits
{
    meta:
        description = "Artifact combines container discovery + token theft + scheduling primitives"
        author = "Arpit Yadav (Intern 2415)"
        reference = "https://attack.mitre.org/matrices/enterprise/containers/"
        topic = "RedKross Task 3 - Topic 1"
        maturity = "experimental"

    strings:
        $tok  = "/var/run/secrets/kubernetes.io/serviceaccount/token" ascii
        $sock = "/var/run/docker.sock" ascii
        $api1 = "/api/v1/namespaces" ascii
        $api2 = "selfsubjectaccessreviews" ascii
        $sched1 = "create pod" ascii nocase
        $sched2 = "kubectl exec" ascii nocase
        $esc = "hostPath" ascii

    condition:
        // token/socket access AND api recon AND a scheduling/exec primitive
        (1 of ($tok, $sock)) and (1 of ($api*)) and (1 of ($sched*) or $esc)
}
