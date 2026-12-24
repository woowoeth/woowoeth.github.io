# -*- coding: utf-8 -*-
"""「今日一句」配的那一句第一人称的话：章节 → 处境层里的问句。

为什么要这一层：今日一句原来只有引文加出处，说的是那个人，不是读者。
QP 本来带一个 when 字段（「你或团队处在异常忙碌的一段时期」），第二人称、
具体，但它是条件句——读者得先把自己的处境翻译成这个句式才对得上。
第一人称的问句不用翻译，一眼认出自己。

为什么是手挑而不是算：让程序按二元组重合度自动配，319 条 100% 都配得上，
但抽检 14 条只有 9 条对——哈耶克「知识是分散的」配到了「这个位置我接下来，
可能是个坑」，曼德拉「穿上对手的球衣」配到了「他从一开始就不认同我」。
配错的第一人称句是假共情，比没有更糟（同「艾利克森也卡在这儿」那次）。
把门槛提到只留稳的，覆盖只剩 19%。所以剩下的逐条看引文、看 when、
看这一篇在处境层里挂着哪些问句，一条条挑。挑不准的一条都不写，退回 when。

值必须是 hwx_scenes 里的原句，而且那个问句必须真的引用了这一篇——
两条都在构建时校验，写错就构建失败。
"""

QUOTE_ASKS = {
    "adler/separation-of-tasks": "我总顺着别人，回头就难受。",
    "analects/harmony-not-sameness": "他从一开始就不认同我。",
    "analects/know-what-you-know": "我不懂，但不好意思说。",
    "analects/reciprocity": "我一句话就把人得罪了。",
    "analects/see-how": "第一次打交道，我看什么最准？",
    "art-of-worldly-wisdom/do-and-be-seen": "事是我做的，功是别人的。",
    "art-of-worldly-wisdom/quit-while-winning": "赢了，追下去还是收手？",
    "atomic-habits/identity-first": "我下过很多次决心，每次都断。",
    "atomic-habits/systems-over-goals": "我怎么才能坚持下来？",
    "attachment-theory/strange-situation": "他什么都不跟我讲了。",
    "bai-gui/four-qualifications": "我只会攒钱，不会让钱干活。",
    "bezos/day-one": "现在一切都好，我反而睡不着。",
    "bezos/what-wont-change": "十年之后，哪些还站得住？",
    "bismarck/art-of-the-possible": "退这一步，是务实还是没底线？",
    "bj-fogg/anchor-and-celebrate": "我一坐下就想干点别的。",
    "bj-fogg/tiny-habits": "每次都靠咬牙，撑不了几天。",
    "bowen/differentiation": "家里一有事，我就没了自己。",
    "boyd/ooda": "我一直在接招，节奏不在我手里。",
    "boyd/to-be-or-to-do": "我到底在证明自己，还是在做事？",
    "brene-brown/guilt-not-shame": "过去很久了，我还是觉得自己很糟。",
    "bruce-lee/be-water": "我学的东西太死板了。",
    "bruce-lee/one-kick": "学了就忘，我不知道该练什么。",
    "buffett/circle-of-competence": "买之前，我真的懂它吗？",
    "buffett/swimming-naked": "连着顺了几把，我怕栽跟头。",
    "cacioppo/hypervigilance": "我总觉得别人在躲我。",
    "cacioppo/loneliness-is-a-signal": "来了三年，我一个能约的人都没有。",
    "caesar/clementia": "他明摆着有恶意，我还忍吗？",
    "cal-newport/attention-residue": "一天没干成什么，我却累得说不出话。",
    "cao-cao/burning-the-letters": "话都说绝了，还修得回来吗？",
    "cao-cao/military-farming": "摊子铺开，我拿什么养住？",
    "cao-cao/talent-only": "这人能力强，人品我看不透。",
    "carl-rogers/reflective-listening": "我怎么让他愿意开口？",
    "carl-rogers/unconditional-regard": "他们只报好消息给我。",
    "chris-voss/labeling": "我怎么说才不伤人也不妥协？",
    "chris-voss/thats-right": "我听到的答应，其实没当真。",
    "crowd/assert-repeat-contaminate": "所有人都说这是风口，我慌。",
    "crowd/descent-in-crowds": "我是不是被会上的气氛带走了？",
    "crucial-conversations/safety-first": "我上次的反应，是不是把人吓住了？",
    "crucial-conversations/start-with-heart": "又吵起来了，我已经忘了为什么。",
    "csikszentmihalyi/flow-channel": "太难我慌，太简单我又走神。",
    "dalio/pain-plus-reflection": "这次栽了，我能捡回点什么？",
    "drucker/create-a-customer": "东西是好东西，可就是卖不动。",
    "dweck/praise-the-process": "我该怎么带才不打击人？",
    "einstein/formulating-the-problem": "我是不是根本问错了问题？",
    "epictetus/dichotomy": "这件事根本不由我决定。",
    "epictetus/judgments-not-things": "这件事为什么让我这么难受？",
    "ericsson/not-ten-thousand-hours": "我一直在练，可就是没长进。",
    "excellent-sheep/no-scoreboard": "没人给我题了，我不知道做什么。",
    "fan-li/leave-at-the-top": "我该什么时候退，才不难看？",
    "feng-dao/the-long-happy-old-man": "我这一路的取舍，怎么交代？",
    "feynman/dont-fool-yourself": "这个说法太顺了，我有点犯嘀咕。",
    "finite-and-infinite-games/two-kinds": "赢了这一局，然后呢？",
    "frankl/happiness-ensues": "越怕睡不着，就越睡不着。",
    "frankl/the-last-freedom": "这段日子，到底熬来了什么？",
    "franklin/never-say-certainly": "我是不是把话说得太满了？",
    "franklin/one-virtue-a-week": "这个毛病我改了很多次了。",
    "gottman/repair-attempts": "话说重了，还修得回来吗？",
    "graham/margin-of-safety": "万一错了，我还有退路吗？",
    "graham/mr-market": "跌成这样，我不知道该信谁。",
    "granovetter/no-strong-tie-is-a-bridge": "圈子就这么大，我听不到新消息。",
    "granovetter/weak-ties": "想认识新的人，我不知道从哪起。",
    "grove/inflection-and-cassandras": "汇报都很好，我却总觉得不对。",
    "grove/revolving-door": "要砍的是我亲手做起来的。",
    "guan-zhong/follow-the-people": "松了没用，紧了怕逼走人。",
    "guan-zhong/granaries-first": "我的人吃不饱，谈什么理想。",
    "guiguzi/listen-in-reverse": "我说的都对，可他就是不听。",
    "guiguzi/open-and-close": "谈僵了，谁都不肯先动。",
    "guiguzi/sound-out": "他说得挺好，我有点不敢全信。",
    "guns-germs-steel/axis-of-continents": "我看不出这局面是怎么形成的。",
    "guns-germs-steel/yalis-question": "我们的差距是怎么拉开的？",
    "guo-jia/ten-victories": "对手哪儿都比我强，怎么跟人打。",
    "guo-ziyi/open-gates": "越解释越像心虚，说还是不说？",
    "guo-ziyi/riding-out-alone": "对面人多势众，我只有一张嘴。",
    "han-feizi/form-and-name": "当初没写清楚，现在我们各说各的。",
    "han-feizi/not-counting-on-goodness": "换了一批人，同样的错还在犯。",
    "han-feizi/two-handles": "奖也发了罚也罚了，好像没用。",
    "han-xin/neither-nor": "功劳太大，我反而开始不安。",
    "harvard-study/relationships-predict-health": "拼了这几年，朋友一个个断了。",
    "harvard-study/social-fitness": "活动我去了不少，回来还是一个人。",
    "hayek/fatal-conceit": "我以为规划得够细了。",
    "hot-metal/who-got-across": "我做得来，可说不清为什么这么做。",
    "hu-xueyan/no-cheating": "我在做的事，经得起看吗？",
    "hu-xueyan/the-silk-corner": "摊子铺得太快，我心里没底。",
    "huang/strategic-retreat": "我怎么知道该坚持还是该改？",
    "huang/zero-billion-markets": "这块现在太小，我进不进。",
    "huineng/in-the-world": "我非得离开这日子才能修行？",
    "huineng/originally-not-a-thing": "我怎么才能不再反复想它？",
    "huo-qubing/feeding-off-the-enemy": "补给和后勤把我拖住了。",
    "huo-qubing/no-old-manuals": "别人的成功打法，我照搬不动。",
    "inamori/pure-motive": "我做这些，到底为了什么？",
    "inamori/the-multiplier": "我说了很多遍，团队还是没劲。",
    "innovators-dilemma/good-management-fails": "公司照老样子做，我看着悬。",
    "jobs/connecting-the-dots": "我这段没人看见的日子有用吗？",
    "john-ratey/exercise-for-the-brain": "一到下午我就废了。",
    "john-ratey/move-before-you-think": "我一躺下脑子就停不下来。",
    "jung/afternoon-of-life": "越使劲越空，我不懂为什么。",
    "kasparov/advanced-chess": "机器几秒做完我一天的活。",
    "kasparov/process-beats-both": "我把答案交出去，自己没验过。",
    "kevin-kelly/thousand-true-fans": "发出去没人看，我还写不写。",
    "kleinman/disease-and-illness": "查出个病，我要吃一辈子药了。",
    "kleinman/eight-questions": "我最怕的那点，医生没问过。",
    "konnikova/not-manufacturing-trust": "回头看破绽很明显，当时我就是没看见。",
    "konnikova/transition-is-the-window": "换了城市，我谁也不认识。",
    "kristin-neff/not-self-esteem": "我对自己说话，比对谁都狠。",
    "la-rochefoucauld/vice-pays-tribute": "这人有才，但我摸不透他。",
    "lee-kuan-yew/does-it-work": "道理站在我这边，可事办不成。",
    "lee-kuan-yew/from-my-sickbed": "我交出去之后，会不会一团糟？",
    "li-bi/no-office": "我没有权力，还怎么推动事？",
    "li-bi/strike-the-base": "对面比我强，我从哪里下手？",
    "li-ka-shing/knowing-when-to-stop": "赢是赢了，我不知道什么时候停。",
    "li-ka-shing/ninety-percent-failure": "我连自己能撑多久都算不出来。",
    "li-shimin/hearing-all-sides": "汇报都很好，我却总觉得不对。",
    "li-shimin/the-first-debate": "所有人都同意，我反而心虚。",
    "liu-bang/three-i-cannot": "招个比我强的，我压得住吗？",
    "livermore/hope-and-fear-inverted": "亏着的这笔，砍还是扛？",
    "lynch/stomach-not-brain": "我快扛不住了，还要不要扛？",
    "machiavelli/as-it-is": "我跟他讲道理，完全没用。",
    "machiavelli/feared-not-hated": "要让人怕我，还是让人服我？",
    "mandela/rivonia": "起点就不一样，我使劲有用吗？",
    "mandela/springbok-jersey": "原谅是不是等于我认了？",
    "mao/methods-of-work": "我布置下去的事，没人当回事。",
    "mao/on-contradiction": "事情堆在一起，我不知道先动哪个。",
    "mao/on-practice": "看了很多，一到用就想不起来。",
    "mao/on-protracted-war": "速战速决，还是拖下去？",
    "marcus-aurelius/obstacle-is-the-way": "最难的时候，还剩什么是我的？",
    "marcus-aurelius/view-from-above": "火已经上来了，怎么压住？",
    "marks/second-level-thinking": "这是真机会，还是击鼓传花？",
    "marks/taking-the-temperature": "现在到底是开头还是快结束了？",
    "maslach/fix-the-job": "休个假回来，还是那张表。",
    "maslach/six-mismatches": "每天做的事跟我在意的相反。",
    "matsushita/tap-water": "我定多少钱，人才愿意掏？",
    "mencius/force-vs-virtue": "我压得住人，却服不了人。",
    "mencius/people-first": "我的人只是照做，没人真的上心。",
    "montessori/help-me-do-it-myself": "我该管到什么程度？",
    "munger/invert": "没人反对，我反而不放心。",
    "munger/latticework": "我只会学校教的那一套。",
    "murakami/no-one-asked-you-to": "我做的东西越来越像别人的。",
    "murakami/stop-while-it-flows": "开头总是有劲，后面就断了。",
    "musashi/no-favorite-weapon": "我习惯的那套打法，这次不管用。",
    "musashi/two-ways-of-seeing": "我盯着眼前，反而看丢了大局。",
    "musk/first-principles": "这个成本压不下去，我卡住了。",
    "napoleon/decisive-point": "整体拼不过，我还有哪块能赢？",
    "napoleon/sublime-to-ridiculous": "赢了，追下去还是收手？",
    "naval/assets-while-you-sleep": "我按工时收，越做越不值钱。",
    "nietzsche/gazing-into-abyss": "我怕自己越斗越像对手。",
    "nietzsche/what-does-not-kill": "我这个年纪从头来，太晚了吗？",
    "nonviolent-communication/needs-behind-blame": "同一件事我们吵了很多次了。",
    "nonviolent-communication/observation-not-evaluation": "我一提，就变成我在抱怨。",
    "old-regime/centralization-survived": "换了新领导，还是老样子。",
    "old-regime/most-dangerous-moment": "一改就出乱子，不改又不行。",
    "on-war/continuation-of-politics": "我到底为什么要打这一仗？",
    "on-war/friction": "计划挺好，落到地上就走样。",
    "paul-graham/default-alive": "没了收入，我不知道能撑多久。",
    "popper/falsifiability": "这个说法太顺了，我有点犯嘀咕。",
    "popper/seek-refutation": "我查的资料全都在支持我。",
    "rat-park/rat-park": "我知道不好，可就是停不下来。",
    "rat-park/vietnam-veterans": "换了环境，我还是老样子。",
    "records-of-the-grand-historian/no-praise-no-hiding": "我想把它记下来，又怕难看。",
    "ren-zhengfei/huaweis-winter": "日子正好，我该准备什么？",
    "ren-zhengfei/sound-of-gunfire": "别的部门就是不配合我。",
    "sapiens/fictions-that-cooperate": "这些规矩谁定的，我就得认吗？",
    "sapiens/wheat-domesticated-us": "日子越过越好，我却越来越不快活。",
    "sapolsky/predictability": "压力不算大，我却一直绷着。",
    "sapolsky/stress-mismatch": "我这根弦绷了太久了。",
    "satir/coping-stances": "一到家里，我就变成另一个人。",
    "satir/iceberg": "我们说的根本不是同一件事。",
    "scarcity/bandwidth-tax": "越缺钱，我越容易做错决定。",
    "scarcity/tunneling": "眼前的事压着，我顾不上长远。",
    "schelling/binding-yourself": "把退路堵死，是勇还是蠢？",
    "schelling/focal-points": "没法商量，我只能猜他会怎么走。",
    "seneca/on-anger": "家里一有事，我整个人就乱了。",
    "shang-yang/law-above-rank": "该罚的是跟我最久的人。",
    "sima-yi/eight-days": "我总在追着别人的节奏跑。",
    "sima-yi/waiting": "对手自己乱起来了，我要不要插一手。",
    "simons/slave-to-the-model": "直觉和数据打架，我听哪个？",
    "socrates/knowing-not-knowing": "我不懂，但不好意思说。",
    "socrates/midwifery": "我说了不算，得让他自己想到。",
    "soros/knowing-when-wrong": "我死活不肯承认这次买错了。",
    "soros/reflexivity": "越涨我越怕，越怕越想追。",
    "sovereign-individual/citizen-to-customer": "规则别人定的，我怎么办？",
    "sovereign-individual/logic-of-violence": "行业在变，我看不懂往哪去。",
    "strategies-of-the-warring-states/burning-the-debts": "我该先让一步换个长远？",
    "strategies-of-the-warring-states/three-mirrors": "身边人说的都是我爱听的。",
    "su-shi/no-bad-people": "我要不要照他的路数回敬？",
    "su-shi/no-wind-no-rain": "过了这么久我还是耿耿于怀。",
    "su-yu/daring-to-state": "我的方案被否了，还要不要争。",
    "sun-tzu/know-both": "我对自己和对手都没底。",
    "sun-tzu/orthodox-and-surprise": "我一直在接招，从没出过招。",
    "sun-tzu/win-before-fighting": "我想在动手前先确认能赢。",
    "sun-tzu/win-without-fighting": "硬碰肯定输，我还有别的路吗？",
    "taleb/skin-in-the-game": "对方有诚意，我怎么判断？",
    "taleb/turkey-problem": "现在好好的，我怕的是往后。",
    "tao-te-ching/reversal": "赚钱太顺，我怕自己看不见风险。",
    "tao-te-ching/usefulness-of-emptiness": "日程排满了，没一件是我自己的。",
    "tao-te-ching/water": "跟烂事纠缠久了，我也变得难看。",
    "tao-te-ching/wu-wei": "那还要不要接着做？",
    "technological-revolutions/bubble-in-the-script": "这轮是真的，还是又一次。",
    "thiel/competition-is-for-losers": "这行早挤满了，我还进吗？",
    "thinking-fast-and-slow/loss-aversion": "亏的时候我比赚的时候难受得多。",
    "thinking-fast-and-slow/wysiati": "我不知道自己不知道什么。",
    "thinking-in-systems/leverage-points": "问题一堆，我先动哪一处？",
    "thomas-gordon/i-message": "这些事总落在我头上。",
    "thomas-gordon/problem-ownership": "孩子在学校被人欺负了。",
    "vygotsky/scaffolding": "什么都问它，我自己不会想了。",
    "wang-jian/asking-for-fields": "我越做越好，上面反而防着我。",
    "wang-jian/sixty-thousand": "摊子越铺越大，我有点怕。",
    "wang-xing/core-not-boundary": "什么该做什么不做，我拿不准。",
    "wang-xing/escape-from-thinking": "我是不是在用忙掩盖不想面对的事？",
    "wang-yangming/innate-knowing": "这次的直觉，我信得过吗？",
    "wang-yangming/polish-on-things": "我看着都会，一动手就不行。",
    "wealth-of-nations/not-benevolence": "道理都讲完了，还是没用。",
    "wealth-of-nations/pin-factory": "我的收入完全绑在工时上。",
    "why-nations-fail/fear-of-creative-destruction": "我上面的人明摆着不想变。",
    "why-nations-fail/two-nogales": "同样的条件，我们差在哪？",
    "wiener/human-use": "能交给它的我都交了，剩下的也是碎活。",
    "wiener/wrote-to-the-union": "现在还没轮到我，我该先做什么。",
    "xiang-yu/sinking-the-boats": "退路已经没有了，只能往前。",
    "xunzi/borrow-from-things": "光靠拼命，我拼不过他们。",
    "xunzi/constant-heaven": "该做的我都做了，还是没用。",
    "xunzi/division-makes-groups": "人不差，可就是拧不成一股。",
    "xunzi/origin-of-rites": "刚接手，我第一条规矩该立什么。",
    "zeng-guofan/recruit-and-test": "简历很好看，可我还是拿不准。",
    "zhang-juzheng/kaocheng": "我交代过了，回来还是走样。",
    "zhang-juzheng/single-whip": "规矩太多太乱，我自己都记不住。",
    "zhang-liang/asking-for-less": "这个功，我要不要去争？",
    "zhang-liang/borrowing-chopsticks": "我怕再提就成了顶撞领导。",
    "zhang-liang/picking-up-the-shoe": "他给我难堪，我忍了这一次。",
    "zhang-yiming/delayed-gratification": "多久看不到结果，我就该停？",
    "zhang-yiming/ordinary-mind": "他每出一招，我都得接吗？",
    "zhu-yuanzhang/heavy-law": "这摊子太烂，我该下重手吗？",
    "zhuangzi/equalizing-things": "他什么都比我快一步。",
    "zhuangzi/ox-carving": "同样的事，我总比别人费劲。",
    "zhuangzi/use-of-uselessness": "越有用的活，越先被替掉了。",
    "zhuge-liang/close-the-worthy": "想破格提一个人，又怕压不住。",
    "zizhi-tongjian/talent-and-virtue": "有本事但我信不过，用不用？",
    "zizhi-tongjian/what-to-keep": "同样的教训我怎么才记得住？",
    "arendt/banality-of-evil": "我解释工作时全是套话。",
    "arendt/thinking-as-a-duty": "规则不由我定，可我想不想清楚由我。",
    "augustine/not-yet": "我想要那个结果，可不想要今天。",
    "cs-lewis/not-replacing-her": "我越想记住他，记住的越不是他。",
    "du-fu/ten-years-in-changan": "这几年没成的日子，我记下来了吗。",
    "fukuzawa/no-one-above": "他比我强，还是只比我早几年。",
    "fukuzawa/practical-learning": "读完这个，我手上多了哪样能用的。",
    "i-ching/arrogant-dragon": "我到顶了吗，还是上面还有一格。",
    "montaigne/learning-to-die": "我怕的是那件事，还是我想象的版本。",
    "ohno/inventory-hides-problems": "我哪个环节总留着余量。",
    "ohno/pull-the-cord": "中间就没有一个人能喊停。",
    "shi-tiesheng/death-is-not-urgent": "我认真想过一遍死这件事吗。",
    "shi-tiesheng/job-is-being-ill": "病成了主业，我还能做什么。",
    "tao-yuanming/eighty-days": "走错了，但好像还没走远。",

    # 2026-09-03 补全：原来 250 条手挑，其余 126 篇落到「用在…」兜底。逐篇对着
    # 金句和这一篇挂着的问句挑了一遍，全站 376 篇现在都有第一人称那一句。
    # 有 20 句被两篇共用——两篇都真答那一问，没为了不重复去凑更差的匹配。
    "adler/teleology": "我删了又加回来，反反复复。",
    "arendt/new-york-at-35": "换了国家，我身上还剩什么是带得走的。",
    "attachment-theory/secure-base": "我是该迁就，还是干脆躲远点？",
    "augustine/the-mind-commands": "我不是没决心，是两个决心在打架。",
    "augustine/the-pear-tree": "我说不出自己为什么会那样。",
    "bai-gui/take-what-others-drop": "别人都在买，我跟不跟？",
    "bhagavad-gita/act-without-clinging": "没有回报的话，我还做不做。",
    "bhagavad-gita/frozen-on-the-field": "我把后果全想了一遍，然后不敢动了。",
    "bhagavad-gita/right-to-the-act": "结果不归我管，那我管什么。",
    "bismarck/iron-and-blood": "要让人怕我，还是让人服我？",
    "bowen/triangles": "两个人的事，总要拉进第三个人。",
    "brene-brown/secrecy-silence-judgment": "有件事我谁都没说过。",
    "cacioppo/not-more-socializing": "想约人，可话到嘴边发不出去。",
    "caesar/the-rubicon": "这一步迈出去就收不回来了。",
    "caigentan/dont-measure-by-yourself": "他做成了，我心里发闷。",
    "caigentan/hide-the-edge": "我怕人看出我没那么行。",
    "caigentan/leave-a-step": "窄路上两个人，我不想先让。",
    "cal-newport/schedule-the-depth": "整块时间总是被切碎。",
    "chu-shijian/oranges-take-five-years": "这事要五年才见结果，我等得起吗。",
    "chu-shijian/orchard-at-74": "七十多了，我还能从头干一件事吗。",
    "chu-shijian/what-he-kept": "没了那个头衔，我还剩什么本事。",
    "churchill/no-one-listened": "说了好几年，还是没人听。",
    "churchill/sixty-five": "这些年攒的，还用得上吗。",
    "churchill/wilderness-years": "没人再找我商量了。",
    "cs-lewis/grief-feels-like-fear": "这感觉不像难过，更像我在怕。",
    "cs-lewis/house-of-cards": "撑着我的那套说法，这回撑不住了。",
    "csikszentmihalyi/leisure-paradox": "我最好的状态去哪了？",
    "curie/journal-of-grief": "有些话我只想说给他听。",
    "curie/the-lecture": "他走了，明天我该干什么。",
    "curie/the-little-curies": "我这身本事，眼下用不上。",
    "dalio/believability": "我凭什么相信自己这次的判断？",
    "drucker/right-things-first": "效率高了，做的还是没用的事。",
    "du-fu/the-child-who-starved": "最该做到的那件，我没做到。",
    "du-fu/the-thatched-hut": "我先要一间房，还是先要个位置。",
    "duan-yongping/dare-to-be-last": "我该现在冲，还是再等等。",
    "duan-yongping/right-things-done-right": "投进去之前，我怎么知道值不值？",
    "dweck/effect-size": "我是不是天生就不如人？",
    "einstein/patent-office": "我这个位置太边缘，学不到东西。",
    "ericsson/deliberate-practice": "练了很久，感觉没什么长进。",
    "excellent-sheep/hurdles": "样样都做得不错，我却不知道要什么。",
    "fan-li/stock-the-opposite": "现在好好的，我怕的是往后。",
    "feng-dao/only-you-can-save": "位置给我了，我看不清风险在哪。",
    "feynman/teach-to-understand": "我以为懂了，一讲就卡壳。",
    "finite-and-infinite-games/playing-with-boundaries": "这些规矩谁定的，我就得认吗？",
    "fukuzawa/signs-in-yokohama": "学了好几年，到了这儿一个字不认识。",
    "gandhi/means-are-seeds": "手段脏了，目的还干净吗？",
    "gandhi/salt-march": "对方来势很硬，我硬碰吗？",
    "gottman/four-horsemen": "我们一吵就收不住。",
    "guan-zhong/buying-deer": "硬碰肯定输，我还有别的路吗？",
    "guo-jia/leave-the-baggage": "摊子铺开，我拿什么养住？",
    "guo-jia/waiting-out-liaodong": "对手自己乱起来了，我要不要插一手。",
    "han-xin/back-to-the-river": "退路是该留着，还是该拿掉。",
    "harvard-study/someone-to-count-on": "半夜出事，我不知道能打给谁。",
    "hayek/knowledge-is-dispersed": "同样的条件，我们差在哪？",
    "hochschild/emotional-labor": "我这些年一直在演一个角色。",
    "hochschild/second-shift": "家里的活，我好像永远做不完。",
    "hot-metal/one-night": "等真换的时候，还来得及吗。",
    "hot-metal/speed-was-the-craft": "我最拿手的那一项，它比我强了。",
    "i-ching/hidden-dragon": "刚到这个位置，我该先动还是先看。",
    "i-ching/peace-and-stagnation": "顺到这个份上了，翻转从哪儿开始。",
    "influence/reciprocity": "客户说走就走，我留不住人。",
    "influence/social-proof": "我是不是被会上的气氛带走了？",
    "innovators-dilemma/small-markets": "这块太小了，值得我进吗？",
    "jobs/focus-is-saying-no": "砍掉的那个也是好主意，我舍不得。",
    "jung/the-persona": "身份没了，我不知道自己是谁。",
    "jung/the-shadow": "有些人我一见就烦，说不上为什么。",
    "kasparov/excuses-cost-years": "我一直在证明它其实不行。",
    "kevin-kelly/direct-relationship": "平台给我流量，可人不是我的。",
    "kleinman/caring-when-curing-fails": "治不好了，我还能做什么。",
    "kristin-neff/three-parts": "道理都懂，我就是对自己客气不起来。",
    "la-rochefoucauld/memory-vs-judgment": "他什么都比我快一步。",
    "li-shimin/boat-and-water": "上次说真话的人，后来怎样了？",
    "liu-bang/changing-mid-sentence": "话说出口才发现说错了。",
    "liu-bang/three-articles": "刚接手，我第一条规矩该立什么。",
    "livermore/sitting-tight": "看对了方向，我还是没拿住。",
    "lynch/tenbagger-at-the-mall": "好东西就在眼前，我看得出吗？",
    "machiavelli/fortune-and-virtu": "该做的我都做了，还是没用。",
    "mao/strategy-of-the-revolution": "想等条件齐了再动，可它总不齐。",
    "marcus-aurelius/morning-preparation": "睡前那会儿，白天的事全回来了。",
    "maslach/three-signs": "我不是累，是整个人空了。",
    "matsushita/umbrella-in-rain": "行情好的时候我该干什么？",
    "mencius/flood-like-qi": "我在做的事，经得起看吗？",
    "montaigne/the-tower": "我想留一块只属于自己的地方。",
    "montaigne/what-do-i-know": "我的短处，能不能自己先说出来。",
    "montessori/prepared-environment": "说了多少遍，他就是不做。",
    "murakami/focus-and-endurance": "我是不是根本没这个天赋。",
    "musk/idiot-index": "该降的都降了，还能从哪下刀？",
    "naval/productize-yourself": "我干的活好像谁都能干。",
    "ohno/five-whys": "这次修的是保险丝还是滤网。",
    "paul-graham/dont-scale": "第一步做大还是先试小的？",
    "perel/not-a-problem-to-solve": "不吵也不亲，我不知道算什么。",
    "perel/quality-not-frequency": "天天在一起，却越来越远。",
    "perel/security-and-desire": "在一起很多年，没感觉了。",
    "pu-songling/collecting-at-the-roadside": "只有碎时间，我也不敢辞职。",
    "pu-songling/forty-years-of-failing": "每次都差一点，我不知道该不该停。",
    "pu-songling/the-side-thing": "花力气的没结果，随手的反而成了。",
    "rat-park/change-the-cage": "戒了很多次，我每次都破功。",
    "records-of-the-grand-historian/i-am-confused": "这件事我到现在都没想明白。",
    "seneca/on-shortness-of-life": "时间在少，我却什么都没做成。",
    "shang-yang/moving-the-pole": "新规矩定了，没人当回事。",
    "shi-tiesheng/not-a-question-to-debate": "为什么偏偏是我。",
    "sima-qian/letter-to-ren-an": "出了那件丑事，我不知道还怎么见人。",
    "sima-qian/one-thing-to-finish": "我找不到一个撑下去的理由。",
    "sima-qian/written-in-adversity": "这段最坏的日子，我做得出东西吗。",
    "simons/simons-principles": "招个比我强的，我压得住吗？",
    "su-shi/east-slope": "存款撑不了几个月了。",
    "su-shi/no-more-writing": "我一直在解释，越解释越糟。",
    "su-shi/three-exiles": "干了这么多年，说没就没了。",
    "su-yu/enlarging-huaihai": "机会比预想的大，我敢不敢加码。",
    "sun-tzu/form-like-water": "整体拼不过，我还有哪块能赢？",
    "tao-yuanming/begging-poem": "选了自己要的路，钱就一直紧。",
    "tao-yuanming/knowing-what-you-dont-want": "想要什么说不出，不要什么我清楚。",
    "thiel/the-contrarian-question": "没人反对，我反而不放心。",
    "thinking-in-systems/structure-drives-behavior": "我一直在骂人，可事没变。",
    "vygotsky/zpd": "我不知道该从哪儿开始练。",
    "wang-yangming/bandits-in-the-heart": "我怕的那一仗，其实在自己心里。",
    "wang-yangming/unity-of-knowing-and-doing": "我知道该做，可就是动不了。",
    "wiener/feedback-not-command": "练了很久，我不知道哪一下做错了。",
    "wu-zetian/promote-and-drop": "我提的人不行，换还是再等等。",
    "wu-zetian/the-manifesto": "我一个人去谈，能谈得下来吗？",
    "xiang-yu/brocade-at-night": "我到底在证明自己，还是在做事？",
    "zeng-guofan/self-watch": "我怕别人发现我其实不行。",
    "zeng-guofan/solid-camp-dull-fight": "只剩笨办法了，还要不要做？",
    "zhu-yuanzhang/delay-the-title": "别人都在抢先，我要不要慢一步。",
    "zhuge-liang/executing-ma-su": "该罚的是我最看重的那个人。",
    "zhuge-liang/longzhong-plan": "我看不出下一步棋该往哪走。",
    # 晋文公
    "jin-wengong/ease-ruins-a-name":
        "这儿太舒服了，舒服得我有点怕。",
    "jin-wengong/the-cut-sleeve":
        "害过我的人，回来找我了。",
    "jin-wengong/three-stages-back":
        "我主动往后撤，算不算认输？",
    # 温尼科特
    "winnicott/joy-to-be-hidden":
        "他关上房门，是不要我了吗？",
    "winnicott/the-compliant-self":
        "我说「都行」，其实心里不行。",
    "winnicott/alone-in-company":
        "我们各干各的，这算是凉了吗？",
    # 林徽因
    "lin-huiyin/the-name-on-the-beam":
        "只有我一个人看出来了，我信不信自己？",
    "lin-huiyin/no-words-for-it":
        "人人都说他走得光荣，我只想哭。",
    "lin-huiyin/letter-from-shanxi":
        "想了很多年的事，我就是迈不出第一步。",
    # 南丁格尔
    "nightingale/do-no-harm":
        "家里人病了，我该从哪下手？",
    "nightingale/the-rose-diagram":
        "数据我都有，可拍板的人就是不看。",
    "nightingale/miss-smith":
        "大家都在夸我，可事情还没做完。",
    # 李清照
    "li-qingzhao/fifteen-carts":
        "东西太多带不走，我先扔哪一样？",
    "li-qingzhao/the-tea-wager":
        "日子过得紧，我们俩还能有什么乐子？",
    "li-qingzhao/a-separate-art":
        "行内的大佬做得不对，我敢不敢点名？",
    # 黄帝内经
    "huangdi-neijing/water-before-thirst":
        "我还没病，现在停是不是太早？",
    "huangdi-neijing/mind-kept-within":
        "我躺下了，脑子还停不下来。",
    "huangdi-neijing/nine-qi":
        "家里一吵，我胸口就发闷。",
    # 凡勃伦
    "veblen/conspicuous-consumption":
        "我买它，是图它好用，还是图人看见？",
    "veblen/ideal-just-out-of-reach":
        "我挣得比以前多了，怎么还是觉得不够。",
    "veblen/costliness-as-beauty":
        "我一降价，反倒没人来问了。",
    # 刘秀
    "liu-xiu/bare-heart":
        "新并进来的人，个个都在防着我。",
    "liu-xiu/retiring-the-generals":
        "他功劳最大，可这个位子他坐不动了。",
    "liu-xiu/the-unaskable-counties":
        "我立的规矩，头一个撞上的是自己人。",
    # 魏征
    "wei-zheng/if-he-had-listened":
        "新东家问我，当年为什么跟他们作对。",
    "wei-zheng/the-pardon-at-cizhou":
        "上面说不追究，可我见他们又翻旧账。",
    "wei-zheng/begin-well-end-well":
        "当初我熬得住，如今日子好了反倒松了。",
    # 墨子
    "mozi/belt-and-sticks":
        "我讲理他都认，可他就是不停手。",
    "mozi/the-good-horse":
        "他就骂我一个，是不是看不上我？",
    "mozi/three-tests":
        "大家都说有用，我拿什么验？",
    # 徐霞客
    "xu-xiake/robbed-on-the-xiang":
        "半路出了大事，我该回头，还是接着走？",
    "xu-xiake/the-crying-child":
        "我心里打鼓，可一直没说出口。",
    "xu-xiake/the-burned-books":
        "别人托我保管的东西，毁在我手里了。",
    "xu-xiake/the-night-we-waited":
        "因为我，大家都慢了一步。",
    "xu-xiake/step-by-step-in-snow":
        "路还长，可我每一步都在试探。",
    "xu-xiake/the-gazetteer-was-wrong":
        "大家都这么说，可我看到的不是这样。",
    "xu-xiake/jingwen-and-the-fire":
        "我替大家扛了事，回头却被怀疑。",
    "xu-xiake/beyond-the-guide":
        "别人看一眼就走，我总想钻进去看。",
    "xu-xiake/jingwens-bones":
        "他没做完的事，我要替他做完吗？",
    # 晏婴
    "yan-ying/price-of-shoes":
        "我想劝老板，又不敢当面顶他。",
    "yan-ying/the-man-he-ransomed":
        "他当面说我无礼，我下不来台。",
    # 修昔底德
    "thucydides/the-strong-do-what-they-can":
        "他只认实力，我讲理有用吗？",
    "thucydides/the-morrow-brought-repentance":
        "我气头上定的事，还能收回吗？",
    "thucydides/first-source-that-came-to-hand":
        "几个人讲的版本对不上，我信哪个？",
    # 周公
    "zhou-gong/not-stepping-aside":
        "流言起来了，我躲，还是不躲？",
    "zhou-gong/one-wash-three-times":
        "我位置越高，听到的越少。",
    "zhou-gong/back-to-the-ministers-place":
        "权交出去了，我该站在哪儿？",
    # 赵武灵王
    "zhao-wuling-wang/learn-from-the-lesser":
        "我拉不下脸，向不如我的人学。",
    "zhao-wuling-wang/go-to-the-uncle-first":
        "他们都说老规矩不能改，我怎么推？",
    # 萧何
    "xiao-he/take-the-records":
        "人人都在抢，我该先拿什么？",
    "xiao-he/hunter-and-hounds":
        "我干的是后方的活，没人算我功劳。",
    # 冯异
    "feng-yi/big-tree":
        "别人抢着报功，我不想去挤。",
    "feng-yi/why-the-fear":
        "有人背后告我的状，我怎么回？",
    "feng-yi/lost-at-dawn":
        "没听我的，果然出事了，我还管吗？",
    # 蔺相如
    "lin-xiangru/crooked-on-qin":
        "他给的条件我不信，拒了又是我理亏。",
    "lin-xiangru/two-tigers":
        "我一直让着他，别人说我怂。",
    # 露丝·施瓦茨·考恩
    "cowan/the-helpers-left":
        "家里机器都买齐了，活还是全在我身上。",
    "cowan/effort-saved-time-not":
        "工具快了几倍，我的活一点没少。",
    # 凯恩斯
    "keynes/we-simply-do-not-know":
        "没人说得准的事，我凭什么下注？",
    "keynes/fail-conventionally":
        "我不是看好它，是怕只有我没跟。",
    "keynes/know-what-you-hold":
        "每样都买一点，我其实哪样都不懂。",
    # 罗纳德·科斯
    "coase/price-has-a-cost":
        "这块我自己养人做，还是外包？",
    "coase/harm-goes-both-ways":
        "他碍着我了，我就该让他停？",
    # 迈克尔·波特
    "porter/better-is-not-different":
        "同行都做得更好，我利润反而薄了。",
    "porter/what-not-to-do":
        "同行有的我也得有，对吗？",
    # 爱德华·德西
    "deci/paid-to-play":
        "没人夸我，我就提不起劲。",
    "deci/conditions-not-carrots":
        "我怎么才能让他们自己想干？",
    # 赫伯特·西蒙
    "herbert-simon/good-enough":
        "我总觉得后面还有更好的。",
    "herbert-simon/poverty-of-attention":
        "每天冒出来的新东西，我都怕漏看。",
    # 礼记
    "liji/one-tension-one-release":
        "我一放松下来就有罪恶感。",
    "liji/come-and-eat":
        "他都道歉了，我还端着不肯下来。",
    "liji/open-not-arrive":
        "我忍不住把答案直接告诉他。",
    # 吕氏春秋
    "lushi-chunqiu/eight-observations":
        "我只能凭感觉判断一个人。",
    "lushi-chunqiu/hearing-must-be-checked":
        "没人骗我，可话传到我这就变了。",
    "lushi-chunqiu/the-water-has-risen":
        "我摸的底，说不定早就变了。",
    # 颜氏家训
    "yanshi-jiaxun/wind-blows-down":
        "家里没人说真话，是从我起的吗。",
    "yanshi-jiaxun/teach-before-it-sets":
        "小时候我笑了，现在他不听了。",
    "yanshi-jiaxun/brothers-drift-apart":
        "我对外人客气，对家里人最没耐心。",
    # 加里·贝克尔
    "becker/you-are-the-capital":
        "我一直在给钱找出路，没给自己找。",
    "becker/general-and-specific":
        "我这身本事，出了这家门还值钱吗。",
    # 刘晏
    "liu-yan/money-flows-on-the-ground":
        "钱在我手里转得太慢了。",
    "liu-yan/rank-outweighs-profit":
        "我换了人，位子还是烂。",
    # 白居易
    "bai-juyi/middle-hiding":
        "我想慢下来，又怕没了位置。",
    "bai-juyi/what-i-rank-low":
        "世人爱的，不是我最用力的。",
    # 罗伯特·阿克塞尔罗德
    "axelrod/tit-for-tat":
        "他坑了我一次，我要不要还回去。",
    "axelrod/shadow-of-the-future":
        "他这次答应了，下次还算数吗。",
    # 罗伯特·K·默顿
    "merton/self-fulfilling-prophecy":
        "怀疑一起来，我做什么都像证据。",
    "merton/matthew-effect":
        "一样的活，我没名气就吃亏。",
    # 诺斯古德·帕金森
    "parkinson/work-expands":
        "我给它多久，它就正好用掉多久。",
    "parkinson/officials-make-work":
        "我加了人，事情反而更多了。",
    # 查尔斯·金德尔伯格
    "kindleberger/credit-is-the-fuel":
        "我想跟，可这些钱都是借的。",
    "kindleberger/a-friend-gets-rich":
        "他发财了，我心里不是滋味。",
    # 阿尔伯特·赫希曼
    "hirschman/exit-voice-loyalty":
        "我不满意，可我只会走人。",
    "hirschman/rhetoric-of-reaction":
        "他说了不，我听不出理由。",
    # 尼尔·波斯曼
    "postman/ecological-change":
        "我只是多装了一个工具，怎么全变了。",
    "postman/faustian-bargain":
        "这工具省了谁的事，我说不清。",
    # 伊万·伊里奇
    "illich/two-watersheds":
        "\u5b83\u5f53\u521d\u660e\u660e\u7701\u4e8b\uff0c\u6211\u73b0\u5728\u8bf4\u4e0d\u6e05\u4e86\u3002",
    "illich/effective-speed":
        "\u88c5\u4e86\u4e00\u5806\u7701\u65f6\u95f4\u7684\u5de5\u5177\uff0c\u65e5\u5b50\u53cd\u800c\u66f4\u6ee1\u3002",
    "weil/attention-is-emptying":
        "\u5fd9\u5b8c\u4e00\u6574\u5929\uff0c\u6211\u6ca1\u8bb0\u4f4f\u4efb\u4f55\u4e00\u4ef6\u4e8b\u3002",
    "weil/the-factory-year":
        "\u6211\u5929\u5929\u5728\u5e72\u6d3b\uff0c\u5374\u4e0d\u89c9\u5f97\u90a3\u662f\u6211\u3002",
    "weil/force-makes-things":
        "\u8d62\u4e86\u4e4b\u540e\uff0c\u6211\u6709\u70b9\u4e0d\u8ba4\u8bc6\u81ea\u5df1\u4e86\u3002",

    # 波伏瓦
    "beauvoir/the-torture-of-sisyphus":
        "我天天做完，第二天又回到原点。",
    "beauvoir/one-is-not-born":
        "我这么会看人脸色，是天生的吗？",

    # 克尔凯郭尔
    "kierkegaard/regret-either-way":
        "不管选哪个，我肯定都会后悔。",
    "kierkegaard/lived-forwards":
        "要等我想明白了，才敢选。",

    # 亚里士多德
    "aristotle/three-kinds":
        "我拿他当朋友，他只当我有用。",
    "aristotle/when-a-friend-turns":
        "他变了，我还要认这个朋友吗？",

    # 范仲淹
    "fan-zhongyan/the-quarrel-was-about-the-state":
        "他否了我的方案，往后还得共事。",
    "fan-zhongyan/the-famine-ledger":
        "上头说我做法不对，结果还没出。",

    # 子产
    "zichan/noon-to-dusk":
        "他们按大户的价压我，我怎么谈？",
    "zichan/the-pair-of-rings":
        "他要得不多，给一次又何妨？",

    # 苏秦
    "su-qin/ten-pitches":
        "十家都没谈成，家里人也不看好我。",
    "su-qin/wrong-buyer":
        "我的方案不差，是不是找错了人谈？",

    # 托尔斯泰
    "tolstoy/what-then":
        "做成的越多，我越不知道为了什么。",
    "tolstoy/look-elsewhere":
        "大家都劝我别想太多，可我停不下来。",

    # 约翰·博格
    "bogle/humble-arithmetic":
        "我挑基金只看收益，从没看过费用。",
    "bogle/buy-the-haystack":
        "我挑不出哪只会涨，还要不要投？",

    # 亨利·福特
    "henry-ford/price-first":
        "成本一算，我的价高得没人买。",
    "henry-ford/five-dollar-day":
        "我这边人来了又走，成本怎么降？",

    # 大癫狂
    "popular-delusions/bought-to-sell":
        "我手里这东西，没人接盘还值多少？",
    "popular-delusions/one-by-one":
        "人人都在买，我还用问它是什么吗？",

    # 齐桓公
    "qi-huangong/forced-promise":
        "被逼着答应的事，我还要认吗？",
    "qi-huangong/against-nature":
        "他对我好得反常，我当时怎么没起疑？",

    # 帕斯卡
    "pascal/a-quiet-room":
        "我一静下来，就浑身不自在。",
    "pascal/the-chase-not-the-hare":
        "我追到手，就不想要了。",

    # 卡夫卡
    "kafka/both-blameless":
        "我和我爸，到底是谁的错？",
    "kafka/his-objection":
        "我想好了怎么说，可只想了我这边。",

    # 弗吉尼亚·伍尔夫
    "woolf/thirteen-children":
        "我忙了这么多年，手里没有自己的钱。",
    "woolf/write-in-a-rage":
        "我带着火气做的东西，回头看全歪了。",

    # 熊彼特
    "schumpeter/bombardment-not-a-door":
        "大家都在拼价格，我只能跟着降吗？",
    "schumpeter/getting-things-done":
        "我的新办法明明更好，就是没人肯动。",

    # 曹参
    "cao-can/keep-what-works":
        "接了前任的摊子，我要不要全改？",
    "cao-can/leave-the-markets-alone":
        "每一处我都想管，结果哪件都没做完。",

    # 吴起
    "wu-qi/whom-to-entrust":
        "三件事我都比他强，位子却给了他。",
    "wu-qi/sucking-the-wound":
        "上面待我特别好，我反而心里发毛。",

    # 汉文帝
    "han-wendi/the-slander-law":
        "他们不敢说，是因为说错了会挨罚。",
    "han-wendi/the-horse-at-the-bridge":
        "他冲撞的是我，我想罚得比规矩重。",

    # 谢安
    "xie-an/the-men-behind-the-wall":
        "他暗地里布好了局，我要不要点破？",
    "xie-an/the-broken-clog":
        "人前我一直撑着，没人知道我多紧。",

    # 约翰·洛克
    "locke/open-your-mind-first":
        "他的事我都要问，我的事从不跟他讲。",
    "locke/travellers-in-a-strange-country":
        "他小时候什么都问，现在不问我了。",

    # 罗素
    "russell/twice-as-many-pins":
        "活干得快了，我却不敢早走。",
    "russell/passive-pleasures":
        "下了班，我只剩力气刷手机。",

    # 纳撒尼尔·克莱特曼
    "kleitman/twenty-eight-hours":
        "我想早点睡，可一到点就是不困。",
    "kleitman/low-tide-hours":
        "我半夜醒着，越想越觉得完了。",

    # 孙权
    "sun-quan/busier-than-me":
        "我都工作了，还读书干什么？",
    "sun-quan/where-would-you-go":
        "满屋子都劝我认了，就我心里不服。",

    # 刘备
    "liu-bei/if-fa-zheng-were-here":
        "我在气头上，谁劝都听不进去。",
    "liu-bei/flesh-on-the-thighs":
        "四十多了，我还什么都没建起来。",

    # 王安石
    "wang-anshi/fang-zhongyong":
        "小时候都说我聪明，现在我很普通。",
    "wang-anshi/the-back-cave":
        "大家都要撤，可我还走得动。",

    # 勾践
    "gou-jian/the-gall":
        "从头来，我放不下原来的身份。",
    "gou-jian/hide-the-talons":
        "我准备好了，可现在动手是不是太早？",

    # 孟德尔
    "mendel/pick-the-pea":
        "我想把业余那件事，当真做一回。",
    "mendel/on-the-record":
        "我做得很扎实，可就是没人理。",

    # 舜
    "shun/never-caught":
        "家里人对我狠，我还要管他们吗？",
    "shun/rich-not-ruling":
        "坑过我的是亲兄弟，还帮不帮？",

    # 威廉·詹姆斯
    "william-james/no-exceptions":
        "我总跟自己说，就这一次不算。",
    "william-james/unclamp":
        "我一干活就急，像有人在后面追。",

    # 达尔文
    "darwin/forestalled":
        "我做了很多年，被人抢先说了。",
    "darwin/a-good-days-work":
        "我身体就这样了，还能做成事吗？",

    # 子贡
    "zigong/rich-and-courteous":
        "我想多挣钱，又怕自己变俗。",
    "zigong/ransom-money":
        "我带头不要报酬，怎么没人跟？",

    # 吕不韦
    "lu-buwei/rare-goods":
        "眼前没人当回事，我该开多少价？",
    "lu-buwei/what-merit":
        "我已经退下来了，他怎么还不放心？",

    # 张骞
    "zhang-qian/two-came-back":
        "没人走过的路，我去了要是白跑呢？",
    "zhang-qian/hold-the-tally":
        "被卡在半路好几年，我还往前走吗？",

    # 徐光启
    "xu-guangqi/start-from-the-root":
        "四十多了，我学新东西该从哪本下手？",
    "xu-guangqi/golden-needle":
        "它给的答案都对，可我不知道怎么来的。",

    # 汉武帝
    "han-wudi/luntai-edict":
        "仗已经打了这么久，我该什么时候收手？",
    "han-wudi/after-the-retreat":
        "收了手，我手下这些人往哪儿放？",

    # 梭罗
    "thoreau/count-enough":
        "我想少拼点，可到底要多少才够？",
    "thoreau/ride-or-walk":
        "我拿时间换来的这些，到底值不值？",

    # 陈平
    "chen-ping/return-the-seal":
        "我要走了，怎么走才不留话柄？",
    "chen-ping/let-them-check":
        "我跳过几次槽，新老板凭什么信我？",

    # 达·芬奇
    "leonardo/their-list-first":
        "我什么都能做，可他为什么没回我？",
    "leonardo/show-it-in-the-park":
        "他们怕请错人，我拿什么让他们放心？",

    # 牛顿
    "newton/sold-too-early":
        "我早卖了，看他们还涨，又买回去了。",
    "newton/no-hypotheses":
        "我说不清为什么，能先照数据做吗？",

    # 大卫·李嘉图
    "ricardo/better-at-both":
        "样样我都比他强，为什么还要交给他？",
    "ricardo/the-last-field":
        "我越铺越大，怎么新开的越挣越少？",

    # 林肯
    "lincoln/what-the-horses-have-done":
        "他人缘好，又刚立了功，可就是不动。",
    "lincoln/never-sent-or-signed":
        "我写好了一封骂人的信，发不发？",

    # 赵匡胤
    "zhao-kuangyin/the-snowy-night":
        "最难的那件，我是不是该先啃？",
    "zhao-kuangyin/for-the-law":
        "他功劳是真的，错也是真的，我怎么罚？",

    # 弗洛伊德
    "freud/one-of-yours":
        "我们不吵事了，开始猜对方的心思。",
    "freud/not-as-a-memory":
        "道理我们都懂，一吵还是老样子。",

    # 寇准
    "kou-zhun/three-hundred-thousand":
        "要的拿不到了，剩下那条线我还守吗？",
    "kou-zhun/the-last-stake":
        "事办成了，却被说成我拿他去赌。",

    # 约翰·密尔
    "mill/all-realized":
        "要是全实现了，我好像也不会高兴。",
    "mill/stock-or-stone":
        "越想把自己想通，就越提不起劲。",

    # 司马光
    "sima-guang/step-down":
        "我今天买得起，以后下得来吗。",
    "sima-guang/what-they-copy":
        "我这点花销，孩子会当成平常。",

    # 贾谊
    "jia-yi/self-explained":
        "被挪开以后，我认定自己完了。",
    "jia-yi/widen-himself":
        "碰上一个坏兆头，我当成都完了。",

    # 弗朗西斯·培根
    "francis-bacon/stay-a-little":
        "我再等等，等到的会是什么？",
    "francis-bacon/what-agrees":
        "别人说好的做法，我照做却不舒服。",

    # 柳宗元
    "liu-zongyuan/the-little-bug":
        "我怎么越累越往身上揽？",
    "liu-zongyuan/planting-trees":
        "我盯得这么紧，怎么反而越管越乱？",
}
