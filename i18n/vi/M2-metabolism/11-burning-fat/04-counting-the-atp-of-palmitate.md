---
title: Đếm ATP của palmitate
source: content/M2-metabolism/11-burning-fat/04-counting-the-atp-of-palmitate.md
source_hash: "cea15638"
translator: agent:m2-ch11
reviewed_by: ""
---

Vào tháng Chín, một con chim nâu chân dài đứng trên bãi bồi ở Alaska, bụng nó tròn căng chất béo. Con choắt mỏ thẳng đuôi vằn, *Limosa lapponica*, sắp bay một mạch tới New Zealand. Bảy con cái mang một máy phát nhỏ đã bay từ 8 100 tới 11 700 kilômét mà không đáp xuống, và chúng ở trên không từ sáu tới chín ngày [@gill2009].

Trong bình nhiên liệu có gì? Người ta đã đo chín con đực non chết trong một tai nạn vào lúc bắt đầu một chuyến bay như thế. Trong 367 gam có 201 gam là chất béo. Đó là 55 phần trăm con chim [@piersma2021]. Vì sao là chất béo mà không phải đường? Bạn trả lời được câu này bằng một phép đếm.

## Mỗi khoản thu một dòng

Hãy lấy một phân tử palmitate. @sec:four-steps-again-and-again có danh sách những gì nó cho: 8 acetyl-CoA, 7 $\mathrm{FADH_2}$ và 7 NADH. Ba con số từ các chương trước đổi danh sách ấy ra ATP. [[electron-transport-chain|Chuỗi hô hấp]] cho khoảng 2,5 ATP với mỗi NADH và khoảng 1,5 với mỗi $\mathrm{FADH_2}$ (Chương 7, Chuỗi hô hấp). Một nhóm acetyl bị đốt trong [[citric-acid-cycle|chu trình Krebs]] cho 3 NADH, 1 $\mathrm{FADH_2}$ và 1 ATP hoặc GTP, nên $3 \times 2.5 + 1.5 + 1 = 10$.

::: example ex:m2-11-palmitate-in-atp (Một palmitate cho bao nhiêu?)
| Dòng | Bao nhiêu | ATP cho mỗi cái | ATP |
| --- | --- | --- | --- |
| $\mathrm{FADH_2}$ từ bảy vòng | 7 | 1,5 | 10,5 |
| NADH từ bảy vòng | 7 | 2,5 | 17,5 |
| acetyl-CoA bị đốt trong chu trình | 8 | 10 | 80 |
| nạp mạch lên coenzyme A | 1 | -2 | -2 |
| **Tổng** | | | **106** |

*Vì sao trừ hai mà không phải trừ một?* Việc nạp biến ATP thành AMP. Để làm ADP từ AMP này, tế bào tiêu phosphate của một ATP thứ hai: $\mathrm{AMP + ATP \rightarrow 2\,ADP}$. Vậy là hai ATP đã thành hai ADP.

*Thử lại danh sách.* Mỗi NADH và mỗi $\mathrm{FADH_2}$ mang tới hai electron. Các vòng cho $14 \times 2 = 28$ electron và tám lượt của chu trình cho $8 \times 4 \times 2 = 64$. Một phân tử oxygen nhận bốn, nên cần $92/4 = 23$ phân tử. Phương trình cân bằng cũng nói vậy: $\mathrm{C_{16}H_{32}O_2 + 23\,O_2 \rightarrow 16\,CO_2 + 16\,H_2O}$.
:::

Ba phần tư số ATP đến từ các nhóm acetyl. Một phần tư còn lại đến từ bảy vòng.

106 có phải là một sự thật của tự nhiên không? Không. Nó là một phép đếm có hai giá trị trung bình làm tròn bên trong. Các sách cũ dùng 3 và 2 cho hai chất mang và được 129. Một tế bào thật nhận được ít hơn 106, vì proton rò trở lại qua màng và một phần của độ chênh trả cho những việc khác (Chương 7 có các lí do). Phần chắc chắn là danh sách: 8, 7, 7 và khoản chi cho việc nạp.

::: check chk:m2-11-old-count
Hãy tính ra con số cũ. Dùng 3 ATP cho NADH và 2 cho $\mathrm{FADH_2}$, với 12 cho một nhóm acetyl.
:::

## So từng gam

Con chim không mang mol. Nó mang gam. Vậy hãy chia cho khối lượng mol. @fig:m2-11-gram-for-gram có kết quả.

::: example ex:m2-11-fat-against-glycogen (Trong một gam có bao nhiêu ATP?)
*Chất béo.* Palmitic acid có \qty{256.4}{g/mol}. Vậy một gam cho $106/256.4 = 0.413$ mol ATP. Một phân tử chất béo trọn vẹn gồm ba palmitic acid cùng glycerol cho gần như vậy, khoảng 0,42.

*Glycogen khô.* Một đơn vị glucose trong mạch có \qty{162.1}{g/mol}. Glucose cho 30 tới 32 ATP. Một đơn vị được cắt khỏi [[glycogen|glycogen]] bằng phosphate tiết kiệm được một ATP, nên hãy lấy 32. Đó là $32/162.1 = 0.197$ mol cho mỗi gam. Chất béo có gấp 2,1 lần.

*Glycogen như nó được trữ.* Glycogen ưa nước. Trong cơ thể, ba tới bốn gam nước đi kèm mỗi gam [@kreitzman1992]. Khi ấy một gam của cái kho ướt này chỉ chứa một phần tư hoặc một phần năm gam glycogen, và cho 0,049 hoặc 0,039 mol. Chất béo có gấp 8 tới 10 lần.
:::

::: figure fig:m2-11-gram-for-gram {fig=m2-11-gram-for-gram width=1 alt="Bốn thanh chỉ lượng ATP từ một gam, tính bằng phần nghìn mol: palmitic acid 413, glycogen khô 197, glycogen với ba phần nước 49, glycogen với bốn phần nước 39. Cạnh mỗi thanh có một gam vẽ thành hình vuông: đầy với hai thanh đầu, đầy một phần tư hoặc một phần năm với glycogen kèm nước."}
Một gam nhiên liệu, và lượng ATP nó cho theo phép đếm của mục này. Các hình vuông cho thấy bao nhiêu phần của gam ấy là nhiên liệu. Phần còn lại, màu xanh, là nước.
:::

Có hai lí do. Lí do thứ nhất là hoá học. Các nguyên tử carbon của chất béo vẫn còn gần như mọi electron của mình, còn carbon của đường thì đã nhường một phần cho oxygen (Chương 3, Các chất mang electron). Lí do thứ hai là cách đóng gói. Giọt mỡ không cho nước vào, còn glycogen giữ nước lại.

Bây giờ hãy nạp glycogen vào con chim thay cho chất béo. Để có lượng ATP của 201 gam chất béo, nó cần $201 \times 0.413/0.049 \approx 1700$ gam glycogen ướt. Đó là hơn bốn lần khối lượng của cả con chim. Nó sẽ không bao giờ rời được mặt đất.

## Nước từ nhiên liệu

Trên biển khơi không có gì để uống. Nhưng hãy nhìn lại phương trình của @sec:where-did-the-ten-kilograms-go. Sự cháy làm ra nước, và một gam chất béo cho hơn một gam nước, vì có thêm oxygen của không khí.

::: estimate est:m2-11-a-bird-drinks-its-fuel (Nhiên liệu làm ra bao nhiêu nước?)
*Cho mỗi gam.* 100 gam chất béo trung bình cho $52 \times 18.02/861.4 \times 100 = 108.7$ gam nước.

*Cho con chim.* Nếu đốt hết cả 201 gam chất béo, nó làm ra $201 \times 1.087 \approx 219$ gam nước. Con số này gần gấp đôi lượng nước có trong cơ thể những con chim được đo, vốn là 31 phần trăm của 367 gam, tức 113 gam [@piersma2021].

*Điều phép tính này không cho thấy.* Con chim cũng thở ra nước, hàng nghìn lần mỗi giờ, và nó dùng một ít protein cùng với chất béo. Hai phía có bằng nhau suốt tám ngày hay không thì không đọc được từ ước lượng này.
:::

::: check chk:m2-11-camel
Có người nói: "Bướu lạc đà chứa đầy nước." Trong bướu có gì? Hãy tính xem một kilôgam của nó cho được bao nhiêu nước, và nói con lạc đà còn phải lấy vào thứ gì khác để làm việc đó, qua cơ quan nào.
:::
