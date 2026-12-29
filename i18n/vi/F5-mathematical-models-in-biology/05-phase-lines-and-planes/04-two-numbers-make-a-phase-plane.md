---
title: Hai con số làm nên một mặt phẳng pha
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/04-two-numbers-make-a-phase-plane.md
source_hash: "2318ca95"
translator: agent:f5-ch05
reviewed_by: ""
---

Hãy nhấc một cây hoa nhỏ mọc từ củ ra khỏi chậu. Phía trên là lá, chúng làm ra đường dưới ánh sáng. Phía dưới là rễ, chúng mang nước về. Không bên nào lớn được nếu thiếu bên kia. Vì thế một con số không đủ để nói cây đang ra sao. Bạn cần hai: khối lượng của lá và khối lượng của rễ.

Cây này và các con số của nó là bịa ra. Gọi $x$ là khối lượng lá và $y$ là khối lượng rễ, cả hai tính bằng gam, và $t$ là thời gian tính bằng tuần. Hãy kể câu chuyện thành một danh sách những khoản được và mất.

- Kho dự trữ trong củ cho lá 4 gam mỗi tuần và cho rễ 1 gam mỗi tuần.
- Mỗi gam rễ mang về nước đủ cho 0,5 gam lá mới mỗi tuần.
- Mỗi gam lá mang tới đường đủ cho 0,5 gam rễ mới mỗi tuần.
- Phần già chết đi. Mỗi tuần cây mất khối lượng với tốc độ 1 gam cho mỗi gam đang có.

Vẽ bằng hộp và mũi tên thì có hai hộp bo góc. Mỗi hộp có một mũi tên đi vào và một mũi tên đi ra. Hai mũi tên đứt nét có dấu cộng bắt chéo giữa chúng, vì hộp này giúp hộp kia. Viết bằng kí hiệu:
$$ \frac{dx}{dt} = 4 + 0.5\,y - x, \qquad \frac{dy}{dt} = 1 + 0.5\,x - y. $$ {#eq:f5-05-bulb}

Mỗi phương trình cần cả hai con số. Vậy một đường pha cho lá không dùng được: ở $x = 5$ lá có thể tăng hoặc giảm, và điều đó tuỳ vào rễ.

## Một trạng thái là một điểm

Hãy vẽ một trục sang phải cho lá và một trục lên trên cho rễ. Khi ấy một cây có 2 gam lá và 1 gam rễ là một điểm. Khi cây lớn, điểm của nó di chuyển và vẽ ra một đường đi.

::: definition def:f5-05-phase-plane (Mặt phẳng pha) {lean="none: a name for a drawing"}
**Mặt phẳng pha** là một hình vẽ có một biến trạng thái trên mỗi trục, để mỗi điểm là một trạng thái của hệ. Một mũi tên tại một điểm cho thấy từ đó trạng thái đi theo hướng nào và nhanh đến đâu.
:::

Hãy đọc nó như một tấm bản đồ. Điểm là nơi hệ đang ở, và đường đi là nơi nó đi tới. Đường đi trên bản đồ không nói gì về giờ giấc. Nếu thời gian là quan trọng, hãy đặt lên đường đi một chấm cho mỗi tuần.

## Một sự thay đổi là một mũi tên

Cây có 2 và 1 gam tiếp theo đi đâu? Hãy hỏi cả hai phương trình. Phương trình thứ nhất cho $\frac{dx}{dt} = 4 + 0.5 \times 1 - 2 = 2.5$, và phương trình thứ hai cho $\frac{dy}{dt} = 1 + 0.5 \times 2 - 1 = 1$. Lá thêm 2,5 gam mỗi tuần và rễ thêm 1 gam mỗi tuần. Vậy hãy vẽ một mũi tên từ điểm ấy: 2,5 phần sang phải và 1 phần lên trên. Một mũi tên có hai phần, và mỗi phương trình cho một phần. @fig:f5-05-plane-arrows vẽ mũi tên này và nhiều mũi tên khác. Hãy thử năm điểm.

| Trạng thái $(x, y)$ | $dx/dt$ | $dy/dt$ | Mũi tên chỉ |
| --- | --- | --- | --- |
| $(2, 1)$ | $+2.5$ | $+1$ | sang phải và lên |
| $(2, 7)$ | $+5.5$ | $-5$ | sang phải và xuống |
| $(9, 1)$ | $-4.5$ | $+4.5$ | sang trái và lên |
| $(9, 7)$ | $-1.5$ | $-1.5$ | sang trái và xuống |
| $(6, 4)$ | $0$ | $0$ | không đi đâu: một điểm bất động |

::: figure fig:f5-05-plane-arrows {fig=f5-05-plane-arrows width=1 alt="Hai phần hình với khối lượng lá từ 0 tới 10 gam sang phải và khối lượng rễ từ 0 tới 8 gam lên trên. Phần a: một điểm ở 2 và 1 với một phần nằm ngang dài 2,5 sang phải, một phần thẳng đứng dài 1, và mũi tên nối chúng. Phần b: một lưới các mũi tên ngắn đều nghiêng về một vòng tròn đặc ở 6 và 4. Một đường đi với một chấm cho mỗi tuần chạy từ 2 và 1 tới vòng tròn."}
Cây củ bịa ra. (a) Một trạng thái và mũi tên của nó, ghép từ hai phần. (b) Nhiều mũi tên, đều vẽ dài bằng nhau, nên chúng cho thấy hướng chứ không cho thấy tốc độ. Các chấm trên đường đi cách nhau một tuần.
:::

Mọi mũi tên dẫn về điểm $(6, 4)$. Đường đi từ $(2, 1)$ theo chúng. Lúc đầu các chấm nằm cách xa nhau và về cuối chúng sát nhau: cây lớn nhanh rồi lắng lại.

::: example ex:f5-05-follow-the-arrows (Hai bước với một cái thước)
Hãy đi theo các mũi tên bằng tay với bước nửa tuần. Đây là cách đi bước ngắn của Chương 3, Tốc độ thay đổi, dùng hai lần cùng lúc.

*Bước 1.* Tại $(2, 1)$ các tốc độ là 2,5 và 1. Nửa tuần thêm một nửa của mỗi số: $2 + 0.5 \times 2.5 = 3.25$ và $1 + 0.5 \times 1 = 1.5$.

*Bước 2.* Tại $(3.25, 1.5)$ các tốc độ là $4 + 0.75 - 3.25 = 1.5$ và $1 + 1.625 - 1.5 = 1.125$. Trạng thái mới là $(4.0, 2.06)$.

Sau một tuần nghiệm chính xác có $(3.77, 1.99)$. Cái thước đi hơi quá, vì nó giữ mỗi tốc độ trong nửa tuần.
:::

## Các đường đi không cắt nhau

Ở mỗi điểm có một mũi tên, vì mỗi phương trình cho một con số ở đó. Vậy hai đường đi không thể cắt nhau. Nếu chúng cắt nhau, trạng thái ở chỗ cắt sẽ có hai hướng cùng một lúc. Math 3.0, Tập N4, có định lí này, cho các tốc độ thay đổi trơn theo trạng thái.

Điều này giúp cây bút chì. Khi bạn đã vẽ một đường đi, mọi đường đi khác phải ở nguyên phía của mình. Nhưng nó chỉ đúng khi hai con số là toàn bộ trạng thái. Nếu mùa hay một con số thứ ba cũng có tác dụng, thì các đường đi trong bức tranh này có thể cắt nhau, vì bức tranh chỉ cho thấy cái bóng của trạng thái.

::: check chk:f5-05-one-arrow
Cây củ có 8 gam lá và 4 gam rễ. Hãy tính cả hai tốc độ và nói bằng lời cây sẽ làm gì tiếp theo. Phác mũi tên.
:::

::: check chk:f5-05-crossing-paths
Có người vẽ hai quần thể ngoài thực địa, thỏ rừng và gà gô, từng năm một, và các đường đi của chúng cắt nhau. Bạn nghĩ tới hai cách giải thích nào?
:::
