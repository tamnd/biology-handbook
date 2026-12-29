---
title: Liên kết đi tới cân bằng
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/01-binding-comes-to-rest.md
source_hash: "7509c940"
translator: agent:f5-ch06
reviewed_by: ""
---

Hãy nghĩ tới một cái chén rỗng trên bề mặt tế bào nấm men. Trong nước quanh nó, các phân tử mùi va đập lung tung, và tới một lúc nào đó có một phân tử rơi vào. Nó được giữ bằng những tiếp xúc yếu, và sau vài phút thì nó lắc mình thoát ra. Cái chén lại rỗng.

Một cái chén thì là chuyện may rủi, nhưng 13 000 cái chén là một đám đông mà bạn có thể đếm. Có hai dòng chạy cùng một lúc: chén trống bắt được một phân tử, và chén đầy mất đi một phân tử. Khi hai dòng bằng nhau, số chén đầy đứng yên.

## Lời, ô và mũi tên

Một phân tử được một phân tử lớn hơn giữ lấy thì gọi là [[ligand>|ligand]] của phân tử ấy, và protein giữ một tín hiệu là một [[receptor>|thụ thể]]. Ta theo dõi ba nồng độ:

- $L$, ligand tự do trong nước;
- $C$, các cặp, tức là những thụ thể đang có một ligand bên trong;
- $R_\mathrm{T}$, mọi thụ thể, trống hay đầy. Con số này giữ nguyên, nên số thụ thể trống là $R_\mathrm{T} - C$.

*Dòng vào.* Khi có nhiều ligand hơn, mỗi thụ thể trống gặp ligand thường xuyên hơn. Vậy dòng các cặp mới là $k_\mathrm{on}\,L\,(R_\mathrm{T} - C)$, trong đó $k_\mathrm{on}$ là một [[rate-constant>|hằng số tốc độ]].

*Dòng ra.* Trong giây tiếp theo, mỗi cặp đều có cùng một khả năng tan ra, dù xung quanh nó có chuyện gì. Vậy dòng này là $k_\mathrm{off}\,C$.

Sự thay đổi là cái đi vào trừ cái đi ra. Đó là một [[rate-equation|phương trình tốc độ]]:

$$ \frac{\mathrm{d}C}{\mathrm{d}t} = k_\mathrm{on}\,L\,(R_\mathrm{T} - C) - k_\mathrm{off}\,C. $$ {#eq:f5-06-binding}

Hãy kiểm tra đơn vị. $C$ tính bằng mol/L, nên vế trái tính bằng mol/L mỗi giây. Ở vế phải, $k_\mathrm{off}$ tính bằng 1/s. Bên cạnh $k_\mathrm{on}$ là tích của hai nồng độ, nên nó tính bằng L/(mol s). @fig:f5-06-receptor-flows (a) vẽ lại đúng câu ấy.

::: figure fig:f5-06-receptor-flows {fig=f5-06-receptor-flows width=1 alt="a: hai ô, thụ thể trống và các cặp, với mũi tên liền cho gắn vào và rời ra, và mũi tên đứt nét có dấu cộng từ ligand và từ mỗi ô. b: số thụ thể mỗi phút theo số thụ thể đầy trên 1 000. Đường rời ra đi lên từ 0 tới 66. Ba đường gắn vào bắt đầu ở 33, 66 và 132 và cắt nó ở 333, 500 và 667."}
Liên kết là hai dòng. (a) Ô và mũi tên: mũi tên liền là dòng, mũi tên đứt nét là ảnh hưởng. (b) Cũng hai dòng ấy cho 1 000 thụ thể của nấm men. Ba đường gắn vào ứng với 11,2; 22,4 và \qty{44.8}{nmol/L} ligand. Ở chỗ các đường cắt nhau, không còn gì thay đổi nữa.
:::

## Lập một bảng bằng tay

Với alpha-factor và thụ thể của nó, người ta đã đo được hai hằng số tốc độ [@raths1988]: $k_\mathrm{on} = \qty{4.9e4}{L/(mol.s)}$ và $k_\mathrm{off} = \qty{1.1e-3}{1/s}$. Lấy \qty{22.4}{nmol/L} ligand. Khi đó $k_\mathrm{on} L$ cũng bằng \qty{1.1e-3}{1/s}. Tức là 0,066 trong một phút, cho cả hai bước. Nói bằng lời: trong một phút, cứ 1 000 thụ thể trống thì 66 cái được lấp đầy, và cứ 1 000 cái đầy thì 66 cái trở nên rỗng. Hãy bắt đầu với 1 000 thụ thể rỗng.

| Phút | Đầy | Trống | Cặp mới, 0,066 của số trống | Cặp mất đi, 0,066 của số đầy |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 1 000 | 66 | 0 |
| 1 | 66 | 934 | 62 | 4 |
| 2 | 123 | 877 | 58 | 8 |
| 3 | 173 | 827 | 55 | 11 |
| 4 | 216 | 784 | 52 | 14 |

(Các số chỉ được làm tròn khi in.) Cứ tính tiếp, hai cột cuối sẽ gặp nhau ở 33, khi có 500 cái đầy và 500 cái trống.

## Mức cân bằng

Để tìm mức ấy thì không cần tới bảng.

::: derivation der:f5-06-level (Mức của các cặp khi cân bằng) {lean="none: a few lines of algebra with positive rate constants"}
Đặt dòng vào bằng dòng ra:
$$ k_\mathrm{on} L\,(R_\mathrm{T} - C) = k_\mathrm{off}\,C. $$
Chia hai vế cho $k_\mathrm{on}$ và viết $K_\mathrm{d} = k_\mathrm{off}/k_\mathrm{on}$:
$$ L\,(R_\mathrm{T} - C) = K_\mathrm{d}\,C. $$
Nhân vế trái ra, rồi chuyển cả hai số hạng có $C$ sang phải:
$$ L\,R_\mathrm{T} = K_\mathrm{d}\,C + L\,C = (K_\mathrm{d} + L)\,C. $$
Chia cho $K_\mathrm{d} + L$:
$$ C = R_\mathrm{T}\,\frac{L}{K_\mathrm{d} + L}. $$ {#eq:f5-06-level}
:::

Con số $K_\mathrm{d}$ là [[dissociation-constant>|hằng số phân li]] của cặp. Nó là một nồng độ.

Hãy thử ba trường hợp.

- *Ít ligand.* Khi $L$ nhỏ hơn $K_\mathrm{d}$ nhiều, mẫu số gần bằng $K_\mathrm{d}$, và $C \approx R_\mathrm{T} L/K_\mathrm{d}$. Ligand gấp đôi thì số cặp gấp đôi: một đường thẳng.
- *Đúng bằng $K_\mathrm{d}$.* Khi ấy phần đầy là $L/(L + L)$, một nửa.
- *Nhiều ligand.* Khi $L$ lớn hơn $K_\mathrm{d}$ nhiều, phân số gần bằng 1, và gần như mọi thụ thể đều đầy. Có thêm ligand cũng không còn chỗ trống.

Vậy chỗ uốn có một nguyên nhân giản dị: số thụ thể có hạn, và một thụ thể đã đầy không nhận thêm được ligand thứ hai.

## Hai con đường tới một con số

Phòng thí nghiệm có thể thử điều này. Hằng số $K_\mathrm{d}$ tìm được từ hai tốc độ, và cũng tìm được từ mức cân bằng mà không cần tới đồng hồ. Nếu mô hình đúng thì hai cách phải cho cùng một số.

::: evidence ev:f5-06-two-ways (Các tốc độ và mức cân bằng có cho cùng một hằng số không?)
*Câu hỏi.* Alpha-factor có gắn vào thụ thể của nó theo kiểu một ligand vào một chén, với mọi chén như nhau, không?

*Phương pháp.* S. K. Raths và các đồng sự làm cho alpha-factor có tính phóng xạ. Họ theo dõi nó gắn vào các tế bào nấm men kiểu *a* nhanh chừng nào và rời ra nhanh chừng nào. Trong một phép thử riêng, họ đo lượng đã gắn khi cân bằng, ở nhiều nồng độ [@raths1988].

*Đối chứng.* Mùi không đánh dấu và những peptide họ hàng tranh nhau cùng những cái chén ấy. Vậy các số đếm đến từ thụ thể.

*Kết quả.* Hai tốc độ là \qty{4.9e4}{L/(mol.s)} và \qty{1.1e-3}{1/s}, nên tỉ số của chúng là \qty{2.2e-8}{mol/L}. Mức cân bằng cho \qty{2.3e-8}{mol/L}. Các chén không ảnh hưởng lẫn nhau.

*Loại trừ.* Một cái chén cần tới hai ligand, hay những cái chén giúp nhau nhiều, sẽ cho đường cong của mức cân bằng một hình dạng khác.

*Còn bỏ ngỏ.* Một bài báo trước đó có \qty{6e-9}{mol/L}, và một bài sau này cũng thấy một nửa số thụ thể đã gắn ở khoảng \qty{6}{nmol/L} [@yi2003]. Tế bào và phương pháp không giống nhau, và ở đây chưa phân định được khác biệt nào là quan trọng.
:::

## Những gì ta đã bỏ qua

Phương trình coi $L$ là một con số cố định. Nhưng mỗi cặp lấy một ligand ra khỏi nước. Điều đó có đáng kể không?

::: estimate est:f5-06-ligand-used (Các tế bào có uống cạn mùi không?)
Lấy một dịch nuôi đục với $10^7$ tế bào trong mỗi mililít, tức $10^{10}$ trong một lít. Một nửa trong số 13 000 thụ thể đang đầy, nên số cặp trong một lít là $10^{10} \times 6500 = 6.5 \times 10^{13}$. Chia cho hằng số Avogadro: $6.5 \times 10^{13} / \const{N_A} = \qty{1.1e-10}{mol}$. Trong một lít, đó là \qty{0.11}{nmol/L}, một phần 200 của \qty{22}{nmol/L} trong nước. Mô hình được phép giữ $L$ cố định.
:::

Với số tế bào nhiều gấp một nghìn lần thì điều này không còn đúng. Một giả định kiểu này sẽ trở lại trong @sec:when-the-enzyme-shortcut-fails, và ở đó nó gãy.

::: check chk:f5-06-still-moving
Khi cân bằng, số thụ thể đầy không đổi. Từng thụ thể thì có còn thay đổi không? Hai con số nào bằng nhau?
:::

::: check chk:f5-06-three-quarters
Ở nồng độ ligand nào, tính theo đơn vị $K_\mathrm{d}$, thì ba phần tư số thụ thể đầy? Còn chín phần mười?
:::
