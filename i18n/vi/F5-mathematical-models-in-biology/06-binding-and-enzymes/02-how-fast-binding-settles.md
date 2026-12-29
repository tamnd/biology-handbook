---
title: Liên kết đi tới cân bằng nhanh chừng nào
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/02-how-fast-binding-settles.md
source_hash: "801bd91e"
translator: agent:f5-ch06
reviewed_by: ""
---

Một bạn tình mới rơi xuống gần tế bào nấm men. Bao lâu thì các cái chén của nó nhận được tin? Một tín hiệu tới muộn một giờ chẳng giúp được bao nhiêu cho một tế bào cứ vài giờ lại phân chia một lần.

## Nhìn vào khoảng cách

Hãy trở lại cái bảng ở mục trước, với mức cân bằng là 500. Ở mỗi phút, hãy ghi xem còn thiếu bao nhiêu.

| Phút | Đầy | Khoảng cách tới 500 | Khoảng cách chia cho khoảng cách ngay trước |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 500 | |
| 1 | 66 | 434 | 0,868 |
| 2 | 123 | 377 | 0,868 |
| 3 | 173 | 327 | 0,868 |
| 4 | 216 | 284 | 0,868 |

Mỗi phút, khoảng cách mất đi cùng một phần, 0,132 của chính nó, và số này bằng $0.066 + 0.066$. Một khoảng cách co lại như vậy là [[exponential-decay|suy giảm theo hàm mũ]].

::: derivation der:f5-06-gap (Khoảng cách co lại với một tốc độ cố định) {lean="none: a linear equation of the first order; Math 3.0, Volume N4, has the theorem"}
Nhân @eq:f5-06-binding ra và gom hai số hạng có $C$:
$$ \frac{\mathrm{d}C}{\mathrm{d}t} = k_\mathrm{on} L R_\mathrm{T} - (k_\mathrm{on} L + k_\mathrm{off})\,C. $$
Viết $r = k_\mathrm{on} L + k_\mathrm{off}$ cho dấu ngoặc, và đưa nó ra phía trước:
$$ \frac{\mathrm{d}C}{\mathrm{d}t} = r\,\Big(\frac{k_\mathrm{on} L R_\mathrm{T}}{r} - C\Big) = r\,(C_\mathrm{rest} - C). $$
Phân số ấy chính là mức cân bằng: chia cả tử và mẫu cho $k_\mathrm{on}$ thì bạn được @eq:f5-06-level. Bây giờ gọi khoảng cách là $u = C_\mathrm{rest} - C$. Mức $C_\mathrm{rest}$ không đổi, nên $u$ thay đổi ngược với $C$:
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = -r\,u, \qquad\text{so}\qquad u(t) = u(0)\,\mathrm{e}^{-r t}. $$
Thay $u$ trở lại. Khi lúc đầu chưa có cặp nào thì $u(0) = C_\mathrm{rest}$, và
$$ C(t) = C_\mathrm{rest}\,(1 - \mathrm{e}^{-r t}), \qquad r = k_\mathrm{on} L + k_\mathrm{off}. $$ {#eq:f5-06-settle}
:::

::: remark rem:f5-06-recall-exp (Phần giải tích mà bạn cần ở đây)
Hàm $\mathrm{e}^{-rt}$ có độ dốc bằng $-r$ nhân với giá trị của chính nó. Sau thời gian $\ln 2/r = 0.693/r$, nó giảm còn một nửa, và sau hai lần thời gian ấy thì còn một phần tư. Phương trình $\mathrm{d}u/\mathrm{d}t = -ru$ không có nghiệm nào khác ngoài các bội của nó: Math 3.0, Tập N4, có định lí này.
:::

Hãy thử kết quả. Tại $t = 0$, hàm mũ bằng 1 và $C$ bằng không. Khi không có ligand thì $r = k_\mathrm{off}$, và các chén đầy cạn dần với tốc độ rời ra.

## Điều bất ngờ: hai tốc độ cộng lại

Tốc độ đi tới cân bằng là *tổng* của tốc độ gắn vào và tốc độ rời ra. Nhiều người lại chờ đợi hiệu của chúng. Nhưng khoảng cách khép lại từ cả hai phía. Khi số cặp tăng, càng ít chén trống để nhận ligand mới, và càng nhiều chén đầy mất đi ligand của mình. Cả hai điều ấy đều đưa mức cân bằng tới gần hơn.

Vậy thêm ligand thì mức được nâng lên và thời gian chờ ngắn lại.

| Ligand (nmol/L) | $L/K_\mathrm{d}$ | Phần đầy khi cân bằng | Tốc độ $r$ (1/s) | Khoảng cách còn một nửa sau |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0,0011 | 10,5 phút |
| 2,24 | 0,1 | 0,09 | 0,0012 | 9,5 phút |
| 22,4 | 1 | 0,50 | 0,0022 | 5,3 phút |
| 224 | 10 | 0,91 | 0,0121 | 1,0 phút |

Điều này trả lời câu dự đoán thứ nhất ở đầu chương: với mùi mạnh gấp mười lần, các chén đi tới cân bằng sớm hơn khoảng năm lần. @fig:f5-06-settling (a) vẽ ba trong các trường hợp này.

::: figure fig:f5-06-settling {fig=f5-06-settling width=1 alt="a: phần thụ thể đầy theo thời gian, từ 0 tới 40 phút. Ba đường cong nằm ngang dần ở 0,09; 0,50 và 0,91. Một vòng tròn rỗng đánh dấu một nửa của mỗi mức, ở 9,5; 5,3 và 1,0 phút. b: tốc độ đi tới cân bằng theo lượng ligand, một đường thẳng từ 1,1 tới 6,0 phần nghìn mỗi giây ở 100 nanomol trong một lít."}
Đồng hồ của liên kết, tính với các tốc độ của alpha-factor. (a) Nhiều ligand hơn cho một mức cao hơn và một thời gian chờ ngắn hơn. Vòng tròn rỗng đánh dấu một nửa của mỗi mức. (b) Đường thẳng bắt đầu ở $k_\mathrm{off}$, và độ dốc của nó là $k_\mathrm{on}$.
:::

Hình (b) cho thấy người ta đo các tốc độ ấy ra sao. Không ai xem riêng được việc gắn vào, vì việc rời ra bắt đầu ngay lập tức. Nhưng tốc độ đi tới cân bằng thì đọc được từ một đường cong, ở nhiều nồng độ ligand. Đường thẳng qua các giá trị ấy cho tốc độ rời ra ở chân của nó và tốc độ gắn vào ở độ dốc của nó.

## Khi nào chiếc đồng hồ báo rằng bạn sai

Khoảng cách phải co lại với một tốc độ duy nhất. Nếu đường cong đo được có một phần nhanh rồi tới một phần chậm thì có hai loại chén, hoặc có thêm một bước sau khi gắn vào. Và đường trong hình (b) phải luôn thẳng. Nếu nó nằm ngang dần khi nhiều ligand thì có một thứ khác quyết định nhịp độ, chẳng hạn protein đổi hình dạng một cách chậm chạp.

Mô hình cũng bỏ qua vài điều. Ligand tới được tế bào nhờ [[diffusion>|khuếch tán]], và trong nước lặng thì đó có thể là phần chậm. Còn một tế bào sống thì thu các thụ thể vào trong và làm ra những cái mới.

::: check chk:f5-06-why-sum
Một người bạn nói: "Rời ra thì chống lại gắn vào. Vậy ligand càng hay rời ra thì càng lâu mới tới cân bằng." Câu ấy sai ở đâu?
:::

::: check chk:f5-06-wash
Những tế bào có một nửa số chén đầy được chuyển vào nước sạch. Bây giờ tốc độ nào quyết định nhịp độ, và bao lâu thì chỉ còn một phần tư số chén đầy?
:::
