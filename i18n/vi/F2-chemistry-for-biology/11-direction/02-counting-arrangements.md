---
title: Đếm các cách sắp xếp
source: content/F2-chemistry-for-biology/11-direction/02-counting-arrangements.md
source_hash: 3f7d9a5d
translator: agent:f2-ch11
reviewed_by: ""
---

Đại lượng còn thiếu là một phép đếm. Để thấy nó, hãy thu nhỏ bài toán lại cho tới khi bạn có thể đếm bằng tay. Lấy một cái hộp chia thành hai nửa, trái và phải, với vài hạt khí tự do chuyển động trong đó. Mỗi hạt có xác suất nằm ở nửa trái bằng xác suất nằm ở nửa phải. Hãy hỏi một câu đơn giản: có bao nhiêu cách để các hạt được bày ra, và trong các cách đó có bao nhiêu cách trông loang ra thay vì gom lại một bên?

Hãy bắt đầu với bốn hạt, được vẽ trong @fig:f2-11-two-boxes. Mỗi hạt có hai lựa chọn, trái hoặc phải, nên cả bốn hạt cùng nhau có $2 \times 2 \times 2 \times 2 = 16$ cách sắp xếp tất cả. Chỉ một trong mười sáu cách có cả bốn hạt ở bên trái, và chỉ một cách có cả bốn hạt ở bên phải. Mười bốn cách còn lại có các hạt chia giữa hai nửa, hai và hai hoặc ba và một. Các cách bày loang ra phổ biến hơn nhiều vì một lý do mộc mạc: chúng nhiều hơn hẳn.

::: example ex:f2-11-two-boxes (Xác suất để toàn bộ khí ở một bên)
Với $N$ hạt trong một cái hộp chia đôi, mỗi hạt ở bên trái hoặc bên phải, nên có $2^N$ cách sắp xếp tất cả. Đúng hai trong số đó là gom lại ở một bên: tất cả ở bên trái, hoặc tất cả ở bên phải. Vậy xác suất bắt gặp khí gom lại ở một bên là
$$ \frac{2}{2^N} = 2^{1-N}. $$
Với $N = 4$ thì bằng $2^{-3} = \tfrac{1}{8}$: bạn sẽ bắt gặp cả bốn hạt ở một bên khoảng một lần trong tám. Với $N = 100$ thì bằng $2^{-99}$, khoảng $1$ trong $10^{30}$. Với một mol, với $N$ gần $6 \times 10^{23}$, xác suất nhỏ đến mức nó không một lần nào xảy ra trong suốt đời của vũ trụ. Khí lấp đầy hộp một cách đồng đều không phải vì một lực làm nó loang ra, mà vì các cách sắp xếp loang ra nhiều hơn các cách gom lại vượt mọi phép đếm.
:::

::: figure fig:f2-11-two-boxes {fig=f2-11-two-boxes width=0.9 alt="Phía trên, một cái hộp duy nhất chia bởi một đường nét đứt thành một nửa trái và một nửa phải, với bốn chấm nhỏ đánh số trải hai chấm mỗi nửa. Bên dưới nó, một hàng năm cái hộp nhỏ cho thấy các cách chia có thể: cả bốn chấm ở bên trái; ba trái một phải; hai và hai; một trái ba phải; cả bốn ở bên phải. Dưới mỗi hộp là số cách sắp xếp cho cách chia đó: một, bốn, sáu, bốn, một. Một dấu ngoặc đánh dấu hai hộp ở hai đầu, tất cả ở một bên, là hai cách sắp xếp trên mười sáu. Các cách chia đều ở giữa được đánh dấu là phần nhiều."}
Bốn hạt trong một cái hộp chia đôi, và các cách chúng có thể rơi vào. Trong mười sáu cách sắp xếp, chỉ hai cách gom lại trọn vẹn ở một bên, còn mười bốn cách chia giữa hai nửa. Các cách chia đều thì phổ biến vì chúng nhiều hơn. Khi số hạt tăng lên, các trạng thái gom lại trở nên hiếm đến mức biến mất, và khí luôn được thấy loang ra.
:::

Phép đếm các cách sắp xếp có một cái tên và một thước đo. Ludwig Boltzmann đã chỉ ra năm 1877 rằng nó định ra entropy của một trạng thái [@boltzmann1877].

::: definition def:f2-11-entropy (Entropy) {lean="none: a term of chemistry, not a statement of mathematics"}
**Entropy** của một trạng thái, ký hiệu $S$, đo số cách sắp xếp vi mô mà trạng thái cho phép. Hệ thức của Boltzmann cho nó dưới dạng
$$ S = k_\mathrm{B} \ln W, $$
trong đó $W$ là số cách sắp xếp và $k_\mathrm{B}$ là hằng số Boltzmann, $k_\mathrm{B} = \const{k_B}$ [@flowers2019]. Một trạng thái có nhiều cách sắp xếp hơn thì có entropy cao hơn. Entropy được đo bằng jun trên kelvin, J/K, và với một mol thì bằng jun trên mol trên kelvin, J/(mol K). Một thay đổi làm tăng số cách sắp xếp thì có biến thiên entropy dương, $\Delta S > 0$.
:::

Logarit có vai trò quan trọng. Nó biến một phép đếm chạy lên những con số khổng lồ thành một entropy cộng lại một cách nhẹ nhàng, từng bước một. Ghép hai hệ lại và các cách sắp xếp của chúng nhân với nhau, vì mỗi cách sắp xếp của hệ này có thể đi cùng với mỗi cách sắp xếp của hệ kia. Logarit biến tích đó thành một tổng, nên các entropy cộng lại. Đó là lý do vì sao entropy, giống như enthalpy, được đếm theo mol và cộng trên các phần của một phản ứng.

## Điều gì làm tăng entropy

Vài thay đổi mộc mạc làm tăng số cách sắp xếp, và do đó làm tăng entropy. Một chất khí loang ra một không gian lớn hơn thì được thêm các cách sắp xếp, như cái hộp đã cho thấy. Một chất rắn nóng chảy thành lỏng, và một chất lỏng hoá hơi, thì được thêm các cách sắp xếp, vì các hạt chuyển động tự do hơn và có thể nằm ở nhiều chỗ hơn. Làm ấm một chất thì làm tăng entropy của nó, vì năng lượng thêm vào có thể được chia cho các hạt theo nhiều cách hơn. Một phản ứng tạo ra nhiều phân tử khí hơn số nó dùng thì làm tăng entropy, vì nhiều hạt tự do hơn nghĩa là nhiều cách sắp xếp hơn. Trong mỗi trường hợp, hệ dịch về phía trạng thái mà nó có thể đạt tới theo nhiều cách nhất.

::: example ex:f2-11-expansion (Entropy của việc để một chất khí loang ra)
Hãy để một mol khí loang ra gấp đôi thể tích ban đầu, nên bây giờ mỗi hạt có hai chỗ để nằm ứng với mỗi một chỗ trước đó. Các cách sắp xếp tăng theo hệ số $2$ cho mỗi hạt, nên mỗi hạt thêm $k_\mathrm{B} \ln 2$ vào entropy. Tính trên một mol, biến thiên entropy mol là
$$ \Delta S = R \ln 2 = \qty{5.76}{J/(mol K)}, $$
trong đó hằng số khí $R = N_\mathrm{A} k_\mathrm{B} = \const{R}$ [@atkins2016]. Biến thiên dương: để khí loang ra thì làm tăng entropy của nó. Đây là giọt thuốc nhuộm ở phần mở đầu, được đếm. Thuốc nhuộm loang ra vì trạng thái loang ra có entropy cao hơn, và không gì đẩy nó ngoài phép đếm các cách sắp xếp.
:::

Vậy entropy là đại lượng thứ hai, cái mà quy tắc của Berthelot đã bỏ sót. Nó không phải một nhiệt lượng và không phải một lực. Nó là một phép đếm xem một trạng thái có thể được dựng theo bao nhiêu cách. Một thay đổi có xu hướng chạy về phía entropy cao hơn vì trạng thái entropy cao là trạng thái mà hệ có thể rơi vào theo nhiều cách nhất. Mục tiếp theo nâng xu hướng này thành một quy luật.

::: check chk:f2-11-count
Một cái hộp chia đôi chứa ba hạt, mỗi hạt có xác suất ở bên trái bằng xác suất ở bên phải. Có bao nhiêu cách sắp xếp tất cả, và bao nhiêu cách có cả ba hạt ở một bên? Xác suất bắt gặp cả ba hạt ở một bên là bao nhiêu?
:::

::: check chk:f2-11-which-way
Với mỗi thay đổi, hãy nói entropy tăng hay giảm: (a) nước đá tan thành nước; (b) hơi nước đọng thành sương; (c) một giọt mực loang khắp nước.
:::

::: check chk:f2-11-log
Entropy là $S = k_\mathrm{B} \ln W$. Hai hệ được ghép lại, và số cách sắp xếp của cặp là tích của hai phép đếm. Hãy giải thích vì sao entropy của cặp là tổng của hai entropy.
:::
