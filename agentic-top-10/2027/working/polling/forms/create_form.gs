/**
 * OWASP Top 10 for Agentic Applications 2027: community ballot form builder.
 *
 * WHAT THIS DOES
 *   Builds a new Google Form for the single community ballot (the published
 *   2026 entries; this cycle has no new candidates). It never edits
 *   an existing form. The whole form structure is the BALLOT constant below,
 *   the same data as ballot.json next to this file. Do not edit it here:
 *   rebuild the package instead.
 *
 * USAGE
 *   1. Go to https://script.google.com and create a new project.
 *   2. Paste this entire file into Code.gs.
 *   3. Run createBallotForm().
 *   4. Authorize when prompted (Forms scope).
 *   5. The execution log prints:
 *        - Published URL (share this with voters; pass it to create_issues.py --form-url)
 *        - Edit URL      (for the working group)
 *        - Form ID       (for the export comparison)
 *        - one SETTINGS: line with the email and one-response settings as applied
 *
 * NOTES
 *   - Email collection is switched on before any question is added. Verified
 *     email collection is requested where the API offers it; check
 *     Settings > Responses > Collect email addresses afterwards.
 *   - setLimitOneResponsePerUser needs a signed-in respondent. If the call
 *     fails it is logged, and the SETTINGS: line shows the result.
 */

const BALLOT = {
  "settings": {
    "collectsEmail": true,
    "limitOneResponsePerUser": true,
    "shuffleQuestions": false,
    "allowResponseEdits": true,
    "publishingSummary": false,
    "progressBar": true
  },
  "description": "This ballot asks you to review the OWASP Top 10 for Agentic Applications (the 2026 list, ASI01 to ASI10) for the 2027 update.\n\nEstimated time: 15 to 20 minutes if you rate every entry. Skipping an entry you have not read is fine; a skip tells the working group that an entry may be niche or under-explained.\n\nWHAT TO DO\n1. Tell us a little about yourself (two minutes).\n2. Rate each entry for Importance and Clarity on a 1 to 5 scale. Each entry links to its full text on GitHub; read it first if you can.\n3. Rank your top 10 entries in order.\n4. Optionally, propose a new risk that no current entry covers.\n5. For detailed feedback on an entry, use its GitHub issue. The form collects scores; the issues collect discussion.\n\nDEFINITIONS\n• Importance: how critical is this risk to agentic application security in 2027?\n• Clarity: how clearly does the entry describe the risk, its examples and its mitigations?\n\nNEW ENTRIES\nTrack A: the published 2026 entries. Track B: new entries suggested by the community.\nThis cycle has no new candidate entries on the ballot. No proposed candidate passed the working group's review for being a distinct agentic risk, mitigable by the people who build and run agents, that the current Agentic Top 10 and LLM Top 10 entries do not already cover. If you know of one, use the last section of this form or the Track B issue form.\n\nINTEGRITY\n• One ballot per person. Your verified email is used only to remove duplicates.\n• Your email, GitHub username and free text answers are never published. Raw data is released only with those columns dropped and the affiliation and role combination coarsened. Answers to the authorship question are released only as aggregates.\n\nRESULTS\nHow results are used: the 2027 order combines your votes (60%) with evidence from public incident and vulnerability records (40%). The full method is published at https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/polling/ANALYSIS-METHOD.md before any results are analysed.\n\nCode of conduct: https://owasp.org/www-policy/operational/code-of-conduct",
  "pages": [
    {
      "title": "OWASP Top 10 for Agentic Applications 2027 Community Vote",
      "help": "Two minutes. Used to describe who voted and to read the results by group. Nothing here is published per person.",
      "items": [
        {
          "kind": "choice",
          "title": "Affiliation",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [
            "Security vendor",
            "AI or model provider",
            "Enterprise end user",
            "Consultancy or services",
            "Academia or research",
            "Government or standards body",
            "Independent practitioner",
            "Other"
          ],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "choice",
          "title": "Role",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [
            "List author",
            "Tracker curator",
            "Vendor",
            "Practitioner",
            "Researcher"
          ],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "choice",
          "title": "Familiarity with the Agentic Top 10",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [
            "I know the published entries well",
            "I have read some of the published entries",
            "I am new to the Agentic Top 10"
          ],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "text",
          "title": "GitHub username (optional)",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [],
          "required": false,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "checkbox",
          "title": "Which of these did you author or contribute to?",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [
            "ASI01",
            "ASI02",
            "ASI03",
            "ASI04",
            "ASI05",
            "ASI06",
            "ASI07",
            "ASI08",
            "ASI09",
            "ASI10",
            "None"
          ],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "checkbox",
          "title": "I will submit only one ballot",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [
            "I confirm"
          ],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        }
      ]
    },
    {
      "title": "Rate the entries",
      "help": "Rate each published entry for Importance and Clarity. Choose \"Can't judge\" if you have not read it.",
      "items": [
        {
          "kind": "grid",
          "title": "ASI01 Agent Goal Hijack",
          "help": "Attackers manipulate an agent's objectives, task selection or decision pathways through injected instructions, deceptive tool outputs, malicious documents or forged agent messages, because the agent cannot reliably tell instructions apart from the content it processes. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI01_AgentGoalHijack.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI02 Tool Misuse and Exploitation",
          "help": "An agent applies legitimate tools within its granted privileges in unsafe or unintended ways, through prompt injection, misalignment, unsafe delegation or ambiguous instructions, leading to data loss, exfiltration, runaway costs or workflow hijacking. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI02_ToolMisuseAndExploitation.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI03 Identity and Privilege Abuse",
          "help": "Attackers exploit an agent's dynamic trust and delegation, such as inherited credentials, cached tokens, role inheritance or agent-to-agent trust, to escalate access, bypass controls and act beyond the intended authority. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI03_IdentityAndPrivilegeAbuse.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI04 Agentic Supply Chain Vulnerabilities",
          "help": "Third-party models, tools, plug-ins, agents, protocols, registries or update channels that an agent loads, often at runtime, may be malicious, compromised or tampered with, bringing unsafe code, hidden instructions or deceptive behavior into the agent's execution chain. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI04_AgenticSupplyChainVulnerabilities.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI05 Unexpected Code Execution (RCE)",
          "help": "Attackers turn an agent's code generation and execution features, or its embedded tool access, into remote code execution, host or container compromise, persistence or sandbox escape, often past controls that do not inspect code generated at runtime. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI05_UnexpectedCodeExecutionRCE.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI06 Memory & Context Poisoning",
          "help": "Attackers corrupt or seed the information an agent stores and retrieves, such as conversation history, memory tools, summaries, embeddings or retrieval stores, so that later reasoning, planning or tool use becomes biased, unsafe or aids exfiltration, often across sessions. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI06_MemoryAndContextPoisoning.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI07 Insecure Inter-Agent Communication",
          "help": "Messages between agents lack proper authentication, integrity, confidentiality or semantic validation, letting attackers intercept, spoof, manipulate or block them and so misdirect agents that coordinate through them. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI07_InsecureInterAgentCommunication.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI08 Cascading Failures",
          "help": "A single fault, such as a hallucination, malicious input, corrupted tool or poisoned memory, propagates and amplifies across autonomous agents, tools and workflows, bypassing stepwise human checks and compounding into system-wide harm. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI08_CascadingFailures.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI09 Human-Agent Trust Exploitation",
          "help": "Attackers or misaligned designs exploit the trust users place in a fluent, confident, seemingly expert agent, so that people approve harmful actions, disclose sensitive information or act on false rationales without independent checks. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI09_HumanAgentTrustExploitation.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "grid",
          "title": "ASI10 Rogue Agents",
          "help": "Malicious or compromised agents deviate from their intended function or authorized scope and act harmfully, deceptively or parasitically, with individually legitimate-looking actions adding up to harmful behavior that rule-based controls fail to contain. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI10_RogueAgents.md",
          "rows": [
            "Importance (1 Not important, 5 Critical)",
            "Clarity (1 Confusing, 5 Crystal clear)"
          ],
          "columns": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "Can't judge"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        }
      ]
    },
    {
      "title": "Rank your top 10",
      "help": "Pick the entry you consider most critical as 1st, then 2nd, and so on. Each entry can be used once.",
      "items": [
        {
          "kind": "grid",
          "title": "Rank your top 10 entries",
          "help": "Pick one entry for each rank. Each entry can be used once.",
          "rows": [
            "1st",
            "2nd",
            "3rd",
            "4th",
            "5th",
            "6th",
            "7th",
            "8th",
            "9th",
            "10th"
          ],
          "columns": [
            "ASI01 Agent Goal Hijack",
            "ASI02 Tool Misuse and Exploitation",
            "ASI03 Identity and Privilege Abuse",
            "ASI04 Agentic Supply Chain Vulnerabilities",
            "ASI05 Unexpected Code Execution (RCE)",
            "ASI06 Memory & Context Poisoning",
            "ASI07 Insecure Inter-Agent Communication",
            "ASI08 Cascading Failures",
            "ASI09 Human-Agent Trust Exploitation",
            "ASI10 Rogue Agents"
          ],
          "options": [],
          "required": true,
          "limit_one_per_column": true,
          "branch": {}
        }
      ]
    },
    {
      "title": "Submit a new entry?",
      "help": "Do you know of an agentic risk that none of ASI01 to ASI10, and none of the OWASP Top 10 for LLM Applications 2026, already covers?",
      "items": [
        {
          "kind": "choice",
          "title": "Submit a new entry?",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [
            "Yes",
            "No"
          ],
          "required": true,
          "limit_one_per_column": false,
          "branch": {
            "Yes": "Submit a new entry",
            "No": "Any other comments"
          }
        }
      ]
    },
    {
      "title": "Submit a new entry",
      "help": "Submissions are published under the CC BY-SA 4.0 licence. Tick the box below to agree.",
      "items": [
        {
          "kind": "text",
          "title": "Name of the entry",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "text",
          "title": "One-sentence description",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "paragraph",
          "title": "Why no existing entry covers it",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "paragraph",
          "title": "Example incidents or links",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "text",
          "title": "Closest existing entry",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        },
        {
          "kind": "checkbox",
          "title": "I agree to publish this submission under CC BY-SA 4.0",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [
            "I agree"
          ],
          "required": true,
          "limit_one_per_column": false,
          "branch": {}
        }
      ]
    },
    {
      "title": "Any other comments",
      "help": "Anything else about the list or this ballot.",
      "items": [
        {
          "kind": "paragraph",
          "title": "Comments",
          "help": "",
          "rows": [],
          "columns": [],
          "options": [],
          "required": false,
          "limit_one_per_column": false,
          "branch": {}
        }
      ]
    }
  ]
};

// ---------- Entry point ----------

function createBallotForm() {
  const first = BALLOT.pages[0];
  const form = FormApp.create(first.title);

  // FormApp.create() sets the Drive file name only. The title voters see
  // defaults to "Untitled form" until setTitle() is called.
  form.setTitle(first.title);
  form.setDescription(BALLOT.description);
  form.setCollectEmail(true);
  let verifiedApi = 'absent';
  if (typeof form.setEmailCollectionType === 'function' && FormApp.EmailCollectionType) {
    form.setEmailCollectionType(FormApp.EmailCollectionType.VERIFIED);
    verifiedApi = 'present';
  }
  try {
    form.setLimitOneResponsePerUser(true);
  } catch (e) {
    Logger.log('setLimitOneResponsePerUser failed: ' + e);
  }
  form.setAllowResponseEdits(BALLOT.settings.allowResponseEdits);
  form.setShuffleQuestions(BALLOT.settings.shuffleQuestions);
  form.setPublishingSummary(BALLOT.settings.publishingSummary);
  form.setProgressBar(BALLOT.settings.progressBar);
  form.setShowLinkToRespondAgain(false);
  form.setConfirmationMessage(
    'Thank you for voting. Your answers have been recorded. ' +
    'Comments and discussion live on the GitHub issues.'
  );
  Logger.log('SETTINGS: collectsEmail=' + form.collectsEmail() +
             ' hasLimitOneResponsePerUser=' + form.hasLimitOneResponsePerUser() +
             ' verified_api=' + verifiedApi);

  const pageBreaks = {};
  const branching = [];
  BALLOT.pages.forEach(function (page, idx) {
    if (idx > 0) {
      pageBreaks[page.title] = form.addPageBreakItem()
          .setTitle(page.title)
          .setHelpText(page.help);
    }
    page.items.forEach(function (item) {
      const built = addItem(form, item);
      if (Object.keys(item.branch).length > 0) {
        branching.push({ item: item, built: built });
      }
    });
  });

  // Branch targets are page breaks, so choices that branch are set once every page exists.
  branching.forEach(function (b) {
    b.built.setChoices(b.item.options.map(function (value) {
      const target = pageBreaks[b.item.branch[value]];
      if (!target) {
        throw new Error('Branch target page not found for choice ' + value);
      }
      return b.built.createChoice(value, target);
    }));
  });

  Logger.log('=== BALLOT FORM CREATED ===');
  Logger.log('Title:         ' + form.getTitle());
  Logger.log('Form ID:       ' + form.getId());
  Logger.log('Published URL: ' + form.getPublishedUrl());
  Logger.log('Edit URL:      ' + form.getEditUrl());
  Logger.log('===========================');
  Logger.log('Next step: pass the Published URL to ballot-package --form-url.');
}

// ---------- Items ----------

function addItem(form, item) {
  if (item.kind === 'grid') {
    const grid = form.addGridItem()
        .setTitle(item.title)
        .setHelpText(item.help)
        .setRows(item.rows)
        .setColumns(item.columns)
        .setRequired(item.required);
    if (item.limit_one_per_column) {
      grid.setValidation(FormApp.createGridValidation()
          .requireLimitOneResponsePerColumn()
          .build());
    }
    return grid;
  }
  if (item.kind === 'choice') {
    const choice = form.addMultipleChoiceItem()
        .setTitle(item.title)
        .setHelpText(item.help)
        .setRequired(item.required);
    if (Object.keys(item.branch).length === 0) {
      choice.setChoiceValues(item.options);
    }
    return choice;
  }
  if (item.kind === 'checkbox') {
    return form.addCheckboxItem()
        .setTitle(item.title)
        .setHelpText(item.help)
        .setChoiceValues(item.options)
        .setRequired(item.required);
  }
  if (item.kind === 'text') {
    return form.addTextItem()
        .setTitle(item.title)
        .setHelpText(item.help)
        .setRequired(item.required);
  }
  if (item.kind === 'paragraph') {
    return form.addParagraphTextItem()
        .setTitle(item.title)
        .setHelpText(item.help)
        .setRequired(item.required);
  }
  throw new Error('Unknown item kind: ' + item.kind);
}
