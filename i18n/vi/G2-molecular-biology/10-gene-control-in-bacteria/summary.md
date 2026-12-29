---
title: Tóm tắt
source: content/G2-molecular-biology/10-gene-control-in-bacteria/summary.md
source_hash: "a5836218"
translator: agent:g2-ch10
reviewed_by: ""
---

Một công tắc, một lá phiếu thứ hai, một con số và một virus: @fig:g2-10-summary gói chương này vào một trang.

::: figure fig:g2-10-summary {fig=g2-10-summary width=1 alt="Ba khung. Công tắc: một protein ức chế trên một operator trước các gene Z, Y, A, với một mũi tên từ một chất cảm ứng gỡ nó ra. Con số: một đường cong đi lên rồi nằm ngang ở s chia k. Virus, vẽ hai lần: lúc yên lặng, các protein ức chế ngồi trên các operator 1 và 2 và một mũi tên liền dẫn sang trái vào cI. Lúc bùng phát, Cro ngồi trên 3 và một mũi tên liền dẫn sang phải vào cro."}
:::

*E. coli* ăn glucose trước và lactose sau, với một quãng ngừng 20 đến 30 phút ở giữa (@fig:g2-10-two-phases). Trong quãng ngừng, nó làm ra các protein mà lactose đòi hỏi. Bảng của bài thực hành cho thấy điều đó (@lab:g2-10-glucose-or-lactose; @sec:two-sugars-and-a-pause).

Ba gene dùng lactose làm thành một [operon]{.idx}: một promoter, một RNA thông tin (@def:g2-10-operon). Một [protein ức chế]{.idx} giữ chúng đóng, và các thể đột biến không có nó không bao giờ dừng (@ev:g2-10-genes-enter-a-cell). Một [chất cảm ứng]{.idx} làm cho protein ức chế buông ra. Một tế bào có khoảng chín protein ức chế (@sec:mutants-that-never-stop).

Một [thể lưỡng bội từng phần]{.idx} cho biết cái gì đi được. LacI là một protein và phục vụ cả hai DNA. [Operator]{.idx} là một chỗ và chỉ phục vụ láng giềng của nó (@prin:g2-10-travel). Nó là DNA có hai nửa giống nhau, và một protein ức chế có thể giữ hai operator (@fig:g2-10-repressor-on-dna; @sec:two-copies-tell-what-can-travel).

Khi có glucose, các gene dùng thức ăn khác hầu như không được đọc. Đó là [ức chế dị hoá]{.idx}. IIA tay không chặn protein mang của lactose, và việc này làm phần lớn công việc (@ev:g2-10-is-it-cyclic-amp). CAP cùng AMP vòng giúp polymerase một khi protein ức chế đã rời ra (@sec:glucose-has-the-first-word).

Mức của một RNA thông tin tiến tới $s/k$, và chỉ $k$ quyết định nhịp nhanh chậm (@prop:g2-10-steady-message). Một nửa số RNA thông tin của một *E. coli* lớn nhanh tồn tại chưa đến vài phút (@ev:g2-10-messages-are-short-lived). Với ít phân tử như vậy, các tế bào đơn lẻ khác nhau, và một công tắc tự nuôi mình cho những tế bào bật và những tế bào tắt (@sec:how-much-message-and-for-how-long).

Trong [trạng thái tiềm tan]{.idx}, một phage nằm im trong DNA của tế bào chủ. Protein ức chế và Cro chiếm cùng ba operator theo thứ tự ngược nhau, và tổn thương làm công tắc lật (@mech:g2-10-lambda-switch; @sec:a-virus-with-two-lives).

Cùng một hành động hiện ra ở mỗi thang bậc (@sec:gene-control-in-bacteria-across-scales), và tắt không phải là bằng không (@sec:gene-control-in-bacteria-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| operon | @sec:mutants-that-never-stop |
| protein ức chế | @sec:mutants-that-never-stop |
| chất cảm ứng | @sec:mutants-that-never-stop |
| thể lưỡng bội từng phần | @sec:two-copies-tell-what-can-travel |
| operator | @sec:two-copies-tell-what-can-travel |
| ức chế dị hoá | @sec:glucose-has-the-first-word |
| trạng thái tiềm tan | @sec:a-virus-with-two-lives |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $m$ | số bản của một RNA thông tin trong một tế bào | không | @sec:how-much-message-and-for-how-long |
| $s$ | tốc độ tổng hợp một RNA thông tin | \unit{min^{-1}} | @sec:how-much-message-and-for-how-long |
| $k$ | hằng số phân rã của một RNA thông tin | \unit{min^{-1}} | @sec:how-much-message-and-for-how-long |
| $t_{1/2}$ | thời gian bán huỷ của một RNA thông tin | \unit{min} | @sec:how-much-message-and-for-how-long |

## Nhớ lại

Hãy gấp sách lại và trả lời ra giấy. Ba câu hỏi quay về các phần trước.

::: check chk:g2-10-recall
1. Các tế bào làm gì trong quãng ngừng giữa glucose và lactose?
2. Vì sao ba protein cùng xuất hiện khi các gene *lac* được đọc?
3. Protein ức chế của operon lac gắn vào cái gì, và cái gì làm nó buông ra?
4. Trong một thể lưỡng bội từng phần, một bản thứ hai lành bù được những thay đổi nào?
5. Hãy nêu hai việc glucose làm với các gene *lac*. Việc nào quan trọng hơn khi có glucose?
6. Một RNA thông tin được làm ra với tốc độ $s$ và mất đi với hằng số $k$. Mức ổn định của nó là bao nhiêu? Cái gì quyết định thời gian để tới đó?
7. Protein ức chế và Cro dùng cùng ba operator cho hai mục đích ngược nhau như thế nào?
8. Một phép thử bổ trợ cho biết hai thể đột biến có lỗi ở cùng một gene hay không bằng cách nào? (Tập G1.)
9. RNA polymerase đọc trên mạch nào, và RNA thông tin dài ra theo chiều nào? (Chương 5, Phiên mã.)
10. Một protein dị lập thể làm được điều gì mà một protein cứng nhắc không làm được? (Tập M1.)
:::
