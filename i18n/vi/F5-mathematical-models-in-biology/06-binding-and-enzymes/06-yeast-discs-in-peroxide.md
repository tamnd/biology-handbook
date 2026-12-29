---
title: Đĩa giấy men trong peroxide
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/06-yeast-discs-in-peroxide.md
source_hash: "f14844f9"
translator: agent:f5-ch06
reviewed_by: ""
---

Thả một mẩu giấy tròn có men vào một ly peroxide, nó chìm xuống. Rồi nó bắt đầu sủi bọt. Bọt oxygen mắc vào các sợi giấy, và cái đĩa nổi lên như một quả bóng bay tí hon. Đó là một chiếc đồng hồ cho enzyme. Đĩa nổi lên khi nó đã giữ được một lượng khí nhất định. Nếu lần nào lượng ấy cũng như nhau thì nhanh gấp đôi có nghĩa là mất một nửa thời gian. Vậy $1/t$ là một số đo của tốc độ. Trong Tập F2, bạn đã thấy men sủi bọt trong peroxide, và ở nồng độ thấp thì tốc độ tăng theo nồng độ. Ở nồng độ cao hơn, nó có uốn cong không?

## Một đường thẳng cho một đường cong

Khó mà nhìn bằng mắt để biết một đường cong uốn ra sao. Hãy lấy @eq:f5-06-mm, lật ngược cả hai vế, rồi nhân với $S$:

$$ \frac{1}{v} = \frac{K_\mathrm{M} + S}{V_\mathrm{max}\,S} \qquad\Longrightarrow\qquad \frac{S}{v} = \frac{K_\mathrm{M}}{V_\mathrm{max}} + \frac{1}{V_\mathrm{max}}\,S. $$ {#eq:f5-06-hanes}

Với $v = 1/t$, vế trái là $S$ nhân $t$. Vậy hãy vẽ nồng độ nhân thời gian theo nồng độ. Nếu mô hình đúng, các điểm nằm trên một đường thẳng. Độ dốc của nó là $1/V_\mathrm{max}$. Chân của nó là $K_\mathrm{M}/V_\mathrm{max}$, nên chân chia cho độ dốc bằng $K_\mathrm{M}$.

::: example ex:f5-06-flinn (Bốn thời gian từ một tờ in sẵn)
Một tờ hướng dẫn cho giáo viên có các thời gian mẫu của giấy thấm catalase [@flinn2016]: 8, 11, 18 và 31 giây trong peroxide 2; 1; 0,5 và 0,24 phần trăm. Nồng độ nhân thời gian cho $2 \times 8 = 16$, $1 \times 11 = 11$, $0.5 \times 18 = 9$ và $0.24 \times 31 = 7.4$. Trên giấy kẻ ô, bốn số này nằm sát một đường thẳng có chân 6,4 và độ dốc 4,8. Vậy $V_\mathrm{max}$ là $1/4.8 = 0.21$ mỗi giây, và $K_\mathrm{M}$ là $6.4/4.8 = 1.3$, tính bằng phần trăm. *Thử lại.* Ở 1 phần trăm, đường cong cho $0.21 \times 1/(1.3 + 1) = 0.091$ mỗi giây. Đó là 11 giây, như trên tờ giấy.
:::

Tính bằng mol/L, 1,3 phần trăm vào khoảng 0,4, gấp bốn lần điểm nửa của catalase nấm men ở dạng tự do. Một nghi can là tờ giấy: peroxide phải tìm được đường vào giữa các sợi đã.

## Tới lượt bạn

::: lab lab:f5-06-yeast-and-peroxide (Tốc độ của men có uốn cong không?) {kind=home kit=extras adult=true hazard=2 minutes=75 replicates=5 people=none organisms="saccharomyces-cerevisiae" control="các đĩa có men trong nước thường, và các đĩa thấm nước thường trong peroxide 3 phần trăm"}
*Câu hỏi.* Tốc độ mà men tạo ra oxygen phụ thuộc vào nồng độ peroxide như thế nào? Đó là một đường thẳng hay một đường biết uốn?

*Dự đoán của bạn.* Trong peroxide 0,25 phần trăm, một đĩa nổi lên sau 30 giây. Hãy viết ra thời gian mà bạn chờ đợi ở 3 phần trăm nếu tốc độ tăng theo nồng độ.

::: safety
Chỉ dùng peroxide 3 phần trăm (nước oxy già), loại bán ở hiệu thuốc. Peroxide đặc hơn làm bỏng da và mắt. Đeo kính bảo hộ suốt bài, và đeo găng nếu có. Để hở mọi ly: khí phải thoát ra được, và một bình đậy kín có thể nổ. Không bao giờ trộn peroxide với giấm, nước tẩy hay chất tẩy rửa khác. Không ăn, không uống thứ gì của bài thực hành. Người lớn rót peroxide.
:::

*Bạn cần.* Khoảng \qty{200}{mL} hydrogen peroxide 3 phần trăm, một gói men bánh mì khô, nước máy. Sáu cái ly nhỏ bằng nhau, giấy lọc cà phê, một cái bấm lỗ, một ống bơm nhà bếp hoặc thìa đong, một cái nhíp, đồng hồ, kính bảo hộ, giấy kẻ ô.

*Các bước.*

1. Bấm 60 đĩa từ giấy lọc cà phê. Khuấy một thìa cà phê gạt bằng men khô vào \qty{100}{mL} nước âm ấm. Đợi mười phút, và khuấy lại trước mỗi lần dùng.
2. Đổ vào sáu ly tới cùng một độ cao, mỗi ly \qty{60}{mL}, gồm peroxide và nước: 60 và 0, 40 và 20, 20 và 40, 10 và 50, 5 và 55, 0 và 60. Các nồng độ là 3; 2; 1; 0,5; 0,25 và 0 phần trăm. Ghi nhãn cho từng ly.
3. Để mọi ly và cốc men trong cùng một phòng mười phút, để chúng có cùng nhiệt độ.
4. Nhúng một đĩa vào men trong năm giây. Chạm nó một lần vào miệng cốc cho ráo. Dùng nhíp giữ nó ở đáy ly, thả ra và bấm giờ.
5. Dừng khi đĩa chạm mặt nước. Lấy nó ra ngay. Nếu sau hai phút nó vẫn chưa nổi, ghi "hơn 120".
6. Làm một đĩa trong mỗi ly, theo thứ tự rút thăm. Đó là một vòng. Làm năm vòng, mỗi lần một thứ tự mới.
7. Cho đối chứng thứ hai, nhúng ba đĩa vào nước thường rồi thả vào ly 3 phần trăm.

*Từ thời gian tới tốc độ.* Với mỗi ly, lấy trung vị của năm thời gian. Tính một chia cho nó, rồi tính nồng độ nhân với nó. Vẽ cả hai theo nồng độ. Đọc chân và độ dốc của đường thẳng.

*Số liệu mô phỏng.* Chưa ai làm bài này với bộ dụng cụ của chúng tôi. Các con số ở đây và trong @fig:f5-06-disc-lab là mô phỏng: đường cong của @ex:f5-06-flinn cộng một độ tản mát khoảng 10 phần trăm.

| Nồng độ (phần trăm) | Thời gian trung vị (s) | 1 / thời gian (1/s) | Nồng độ nhân thời gian |
| ---: | ---: | ---: | ---: |
| 3 | 7,0 | 0,143 | 21,0 |
| 2 | 8,0 | 0,125 | 16,0 |
| 1 | 10,9 | 0,092 | 10,9 |
| 0,5 | 18,0 | 0,056 | 9,0 |
| 0,25 | 31,8 | 0,031 | 8,0 |
| 0 | hơn 120 | 0 | |

Đường thẳng qua năm điểm có chân 6,5 và độ dốc 4,8. Nó cho $K_\mathrm{M}$ bằng $6.5/4.8 = 1.4$ phần trăm, trong khi giá trị đưa vào mô phỏng là 1,33.

*Điều gì có thể sai.* Một đĩa có thể xoay cạnh hoặc dính vào thành ly: chỉ được bỏ nó theo một quy tắc mà bạn đã viết ra từ trước. Peroxide đặc làm hại enzyme.

*Dọn dẹp.* Đổ phần còn lại trong các ly xuống bồn với nhiều nước. Đĩa giấy và giấy lọc cà phê bỏ vào thùng rác. Men thì đổ xuống bồn với nước, hoặc đổ vào đống ủ. Rửa ly và rửa tay. Không uống bằng những ly ấy trong cùng ngày.
:::

::: figure fig:f5-06-disc-lab {fig=f5-06-disc-lab width=1 alt="a: một cái ly ở ba thời điểm, với đĩa giấy ở đáy, ở lưng chừng với bọt khí, và ở mặt nước. b: một chia cho thời gian theo nồng độ, từ 0 tới 3 phần trăm, với năm chấm, một đường cong biết uốn và một đường thẳng đứt nét. c: nồng độ nhân thời gian theo nồng độ, với năm chấm gần một đường thẳng bắt đầu ở 6,5."}
Cái đĩa làm đồng hồ. (a) Một đĩa chìm, sủi bọt rồi nổi lên (hình vẽ). (b) Một chia cho thời gian, theo nồng độ; các chấm là số liệu mô phỏng. Đường đứt nét: một tốc độ tăng theo nồng độ. (c) Nồng độ nhân thời gian, với đường thẳng của mô hình.
:::

Khi các điểm nằm trên đường thẳng thì bạn đã cho thấy điều gì? Các con số *cho phép* một mô hình có hai tham số. Bạn chưa hề nhìn thấy một cặp enzyme và peroxide nào. Thật ra catalase làm việc theo hai bước, mỗi bước với một peroxide [@switala2002]. Một mô hình khác có thể cũng uốn cong như vậy.

::: check chk:f5-06-disc-rate
Một đĩa nổi lên sau 10 giây trong một ly và sau 25 giây trong một ly khác. Hai tốc độ khác nhau bao nhiêu lần? Khi nói vậy, bạn đã giả định điều gì?
:::

::: check chk:f5-06-half-the-yeast
Bạn dùng lượng men bằng một nửa. Mô hình nói gì về các thời gian, về $V_\mathrm{max}$ và về $K_\mathrm{M}$?
:::
